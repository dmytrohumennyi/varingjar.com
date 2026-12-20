/**
 * Væringjar II — бекенд електронного складання (усі курси й сесії).
 * Google Apps Script, прив'язаний до Google Таблиці. Інструкція — tools/exams/README.md.
 * Конфігурація кожної сесії (білети, час, вікно складання) читається з сайту: assets/data/exams/<id>.json.
 * Для кожної сесії — свій аркуш «Журнал · <id>», для кожного курсу — «Список · <курс>».
 * Також приймає відгуки на матеріали (action "feedback") — аркуш «Відгуки» і лист з автоматичною темою.
 *
 * Захист:
 *  - особа: одноразовий код на email студента; необов'язковий список студентів (аркуш «Список»);
 *  - повторні спроби: білет і токен сесії закріплені за студентом (email, а також ПІБ + група);
 *    приймається лише перша відповідь; кожен повторний вхід рахується;
 *  - списування: випадковий білет «колодою», серверний час і дедлайн, телеметрія з браузера
 *    (вихід із вкладки, спроби вставити/скопіювати), перевірка схожості з іншими відповідями;
 *  - підробка: квитанція з підписом (SHA-256 із секретом таблиці) для кожної прийнятої відповіді.
 */
const SITE = 'https://varingjar.com';           // звідки брати конфігурацію сесій: SITE/assets/data/exams/<id>.json
const NOTIFY_EMAIL = 'dhumennyi@edu.kpi.ua';     // куди надсилати відповіді
const SHEET_ID = '';                             // ID Google Таблиці (якщо скрипт не прив’язаний до таблиці)
const CODE_TTL_MIN = 15, CODE_MAX_SENDS = 3, CODE_MAX_TRIES = 5;
const SIMILARITY_FLAG = 0.35;                    // поріг схожості відповідей (0–1)
const CODES = 'Коди';
const HEAD = ['Email','ПІБ','Група','Білет','Видано','Дедлайн','Надіслано','Прострочено',
              'Відповідь 1','Відповідь 2','Відповідь 3','Відповідь 4','Відповідь 5','Практичне','Посилання',
              'Токен','Повторних входів','Виходів із вкладки','Поза вкладкою, с','Спроб вставити','Спроб копіювати',
              'Набрано / довжина','Схожість','Квитанція','Браузер',
              'Видано, мс','Дедлайн, мс','Надіслано, мс'];   // точні мітки часу (мс від 1970) — без впливу часового поясу таблиці
const C = {}; HEAD.forEach((h, i) => C[h] = i);

/** Конфігурація сесії з сайту (кеш 10 хв). Білети й правила змінюються без перерозгортання скрипта. */
function exam_(id) {
  if (!/^[a-z0-9][a-z0-9-]{2,60}$/.test(String(id || ''))) throw new Error('bad-exam');
  const cache = CacheService.getScriptCache(), k = 'exam:' + id, hit = cache.get(k);
  if (hit) return JSON.parse(hit);
  const r = UrlFetchApp.fetch(SITE + '/assets/data/exams/' + id + '.json?nocache=' + Date.now(), { muteHttpExceptions: true });
  if (r.getResponseCode() !== 200) throw new Error('no-exam');
  const txt = r.getContentText(); const cfg = JSON.parse(txt);
  try { cache.put(k, txt, 600); } catch (x) {}
  return cfg;
}
function journal_(id) {
  const sh = sh_('Журнал · ' + id, HEAD), h = sh.getRange(1, 1, 1, HEAD.length).getValues()[0];
  if (h.join('|') !== HEAD.join('|')) sh.getRange(1, 1, 1, HEAD.length).setValues([HEAD]);
  return sh;
}
function tsw_(ms) { return 't' + Math.round(ms); }   // мітка часу як текст: таблиця не перетворює її на дату
function tsr_(v) { return v instanceof Date ? v.getTime() : Number(String(v).replace(/^t/, '')); }
function iso_(v) { return new Date(tsr_(v)).toISOString(); }
function txt_(d) { return "'" + fmt_(d); }   // дата як текст — щоб таблиця не перетворювала її у своєму поясі
function rosterName_(course) { return 'Список · ' + course; }

/** Запустіть один раз після вставлення коду. examId — ідентифікатор сесії, напр. 'prvpz-2026-winter'. */
function setup(examId) {
  examId = examId || 'prvpz-2026-winter';
  const cfg = exam_(examId);
  journal_(cfg.id); sh_(rosterName_(cfg.course), ['ПІБ', 'Група', 'Email (необов’язково)']); sh_(CODES, ['Ключ', 'Хеш коду', 'Діє до, мс', 'Спроб', 'Надіслано кодів', 'Вікно з, мс']);
  const p = PropertiesService.getScriptProperties();
  if (!p.getProperty('SECRET')) p.setProperty('SECRET', Utilities.getUuid() + Utilities.getUuid());
  MailApp.sendEmail(NOTIFY_EMAIL, 'Залік: бекенд налаштовано — ' + cfg.id,
    'Таблиця: ' + book_().getUrl() + '\nСесія: ' + cfg.title + '\nБілетів: ' + cfg.tickets.length +
    '\nЩоб допускати лише своїх студентів, заповніть аркуш «' + rosterName_(cfg.course) + '» (ПІБ, група, за бажання email).');
}
function doGet() { return out_({ ok: true, service: 'vj-exam' }); }

function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    lock.waitLock(20000);
    const d = JSON.parse(e.postData.contents || '{}');
    const now = new Date();
    if (d.action === 'feedback') return feedback_(d, now);
    let cfg; try { cfg = exam_(d.exam); } catch (x) { return err_('Невідома або недоступна сесія складання.'); }
    const TICKETS = cfg.tickets, TIME_LIMIT_MIN = Number(cfg.time_limit_min || 60), ALLOWED_DOMAINS = cfg.allowed_domains || [];
    if (cfg.open_from && now < new Date(cfg.open_from)) return err_('Складання ще не відкрито. Початок: ' + fmt_(new Date(cfg.open_from)));
    if (cfg.open_to && now > new Date(cfg.open_to) && d.action !== 'submit') return err_('Складання вже закрито. Повторне складання — на наступній сесії.');
    const name = clean_(d.name, 120), group = clean_(d.group, 20), email = clean_(d.email, 120).toLowerCase();
    if (name.split(/\s+/).length < 2 || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || !group) return err_('Перевірте ПІБ, групу й email.');
    if (ALLOWED_DOMAINS.length && ALLOWED_DOMAINS.indexOf(email.split('@')[1]) < 0) return err_('Використайте університетську пошту: ' + ALLOWED_DOMAINS.join(', '));
    const ros = roster_(cfg.course, name, group, email);
    if (ros === 'no') return err_('Вас немає в списку допущених студентів або дані не збігаються зі списком. Перевірте ПІБ, групу й email або зверніться до викладача.');
    const sh = journal_(cfg.id), rows = sh.getDataRange().getValues(), ckey = cfg.id + '|' + email;
    let idx = -1;
    for (let i = 1; i < rows.length; i++)
      if (String(rows[i][C['Email']]).toLowerCase() === email || (norm_(rows[i][C['ПІБ']]) === norm_(name) && rows[i][C['Група']] === group)) { idx = i; break; }
    const row = idx > 0 ? rows[idx] : null;
    if (row && row[C['Надіслано']] && d.action !== 'submit') return out_({ ok: true, status: 'submitted', submittedAt: iso_(row[C['Надіслано, мс']]) });
    if (row && String(row[C['Email']]).toLowerCase() !== email) return err_('Для цього студента білет уже видано на інший email. Зверніться до викладача.');

    if (d.action === 'code') return sendCode_(ckey, email, name, cfg.title, now);

    if (d.action === 'start') {
      const v = checkCode_(ckey, String(d.code || ''), now);
      if (v !== true) return err_(v);
      const token = Utilities.getUuid();
      if (row) {
        sh.getRange(idx + 1, C['Токен'] + 1, 1, 2).setValues([[token, Number(row[C['Повторних входів']] || 0) + 1]]);
        return out_({ ok: true, status: 'existing', ticket: row[C['Білет']], token: token, issuedAt: iso_(row[C['Видано, мс']]), deadline: iso_(row[C['Дедлайн, мс']]) });
      }
      const used = {}; TICKETS.forEach(t => used[t.n] = 0);
      for (let i = 1; i < rows.length; i++) if (used[rows[i][C['Білет']]] !== undefined) used[rows[i][C['Білет']]]++;
      const min = Math.min.apply(null, Object.keys(used).map(k => used[k]));
      const pool = TICKETS.filter(t => used[t.n] === min);
      const t = pool[rand_(pool.length)];
      const deadline = new Date(now.getTime() + TIME_LIMIT_MIN * 60000);
      const r = HEAD.map(() => ''); r[C['Email']] = email; r[C['ПІБ']] = name; r[C['Група']] = group; r[C['Білет']] = t.n;
      r[C['Видано']] = txt_(now); r[C['Дедлайн']] = txt_(deadline); r[C['Видано, мс']] = tsw_(now.getTime()); r[C['Дедлайн, мс']] = tsw_(deadline.getTime());
      r[C['Токен']] = token; r[C['Повторних входів']] = 0;
      sh.appendRow(r);
      return out_({ ok: true, status: 'new', ticket: t.n, token: token, issuedAt: now.toISOString(), deadline: deadline.toISOString() });
    }

    if (d.action === 'submit') {
      if (!row) return err_('Білет для вас не знайдено. Спершу отримайте білет.');
      if (row[C['Надіслано']]) return err_('Вашу відповідь уже прийнято ' + row[C['Надіслано']] + '. Приймається лише перша відповідь; повторне складання — на наступній сесії.');
      if (!d.token || d.token !== row[C['Токен']]) return err_('Сесія недійсна: білет відкрито в іншому вікні чи пристрої. Отримайте новий код і відкрийте білет знову — чернетка в цьому браузері збережеться.');
      if (Number(d.ticket) !== Number(row[C['Білет']])) return err_('Дані не збігаються з виданим білетом.');
      const a = (Array.isArray(d.answers) ? d.answers : []).slice(0, 6).map((x, i) => clean_(x, i === 5 ? 12000 : 8000, true));
      while (a.length < 6) a.push('');
      const link = clean_(d.link, 500), m = d.meta || {}, late = now.getTime() > tsr_(row[C['Дедлайн, мс']]);
      const typed = Number(m.typed || 0), total = a.join('').length;
      const sim = similarity_(rows, idx, a);
      const receipt = receipt_(cfg.id, email, row[C['Білет']], now, a);
      const vals = {
        'Надіслано': txt_(now), 'Надіслано, мс': tsw_(now.getTime()), 'Прострочено': late ? 'так' : '', 'Відповідь 1': a[0], 'Відповідь 2': a[1], 'Відповідь 3': a[2], 'Відповідь 4': a[3], 'Відповідь 5': a[4],
        'Практичне': a[5], 'Посилання': link, 'Виходів із вкладки': num_(m.blur), 'Поза вкладкою, с': num_(m.away), 'Спроб вставити': num_(m.paste),
        'Спроб копіювати': num_(m.copy), 'Набрано / довжина': typed + ' / ' + total, 'Схожість': sim.text, 'Квитанція': receipt, 'Браузер': clean_(m.ua, 200)
      };
      Object.keys(vals).forEach(k => sh.getRange(idx + 1, C[k] + 1).setValue(vals[k]));
      const t = TICKETS[Number(row[C['Білет']]) - 1], tq = t.q.map(q => q.t || q), tp = t.p.h ? t.p.h + '. ' + t.p.t : t.p;
      const flags = [];
      if (late) flags.push('прострочено');
      if (num_(m.blur) >= 3 || num_(m.away) >= 120) flags.push('виходи з вкладки: ' + num_(m.blur) + ', поза сторінкою ' + num_(m.away) + ' с');
      if (num_(m.paste) > 0) flags.push('спроб вставити текст: ' + num_(m.paste));
      if (total > 200 && typed < total * 0.6) flags.push('набрано вручну лише ' + typed + ' з ' + total + ' символів');
      if (sim.max >= SIMILARITY_FLAG) flags.push('схожість ' + Math.round(sim.max * 100) + ' % з відповіддю: ' + sim.who);
      if (Number(row[C['Повторних входів']] || 0) > 0) flags.push('повторних входів: ' + row[C['Повторних входів']]);
      let body = 'Сесія: ' + cfg.title + '\nСтудент: ' + row[C['ПІБ']] + '\nГрупа: ' + row[C['Група']] + '\nEmail: ' + email + (ros === 'ok' ? ' (є у списку)' : '') + '\nБілет: ' + t.n +
        '\nВидано: ' + row[C['Видано']] + '\nНадіслано: ' + fmt_(now) + '\nКвитанція: ' + receipt + '\n';
      tq.forEach((q, i) => body += '\n' + (i + 1) + '. ' + q + '  [0–' + cfg.points.theory_each + ']\n' + (a[i] || '— без відповіді —') + '\n');
      body += '\nПрактичне завдання [0–' + cfg.points.practical + ']: ' + tp + '\n' + (a[5] || '— без відповіді —') + '\n' + (link ? '\nПосилання: ' + link + '\n' : '');
      const integrity = '\n— Доброчесність —\n' + (flags.length ? 'УВАГА: ' + flags.join('; ') : 'зауважень немає') +
        '\nВиходів із вкладки: ' + num_(m.blur) + '; поза сторінкою: ' + num_(m.away) + ' с; спроб вставити: ' + num_(m.paste) + '; спроб копіювати: ' + num_(m.copy) +
        '\nНабрано вручну / довжина відповідей: ' + typed + ' / ' + total + '\nСхожість з іншими відповідями: ' + sim.text + '\n';
      MailApp.sendEmail({ to: NOTIFY_EMAIL, replyTo: email,
        subject: '[' + cfg.id + '] ' + row[C['ПІБ']] + ', ' + row[C['Група']] + ', білет ' + t.n + (flags.length ? ' ⚠' : ''), body: body + integrity });
      try {
        MailApp.sendEmail({ to: email, replyTo: NOTIFY_EMAIL, subject: cfg.title + ': вашу відповідь прийнято (білет ' + t.n + ')',
          body: 'Вашу відповідь прийнято ' + fmt_(now) + '.\nКод квитанції: ' + receipt + '\nПовторне надсилання неможливе. Результат з’явиться в Кампусі.\n\n' + body });
      } catch (x) {}
      return out_({ ok: true, receivedAt: now.toISOString(), late: late, receipt: receipt });
    }
    return err_('Невідома дія.');
  } catch (x) {
    return err_('Сервер тимчасово недоступний. Спробуйте ще раз за хвилину.');
  } finally {
    try { lock.releaseLock(); } catch (x) {}
  }
}

/** Відгук на навчальний матеріал: лист викладачеві з автоматичною темою + рядок в аркуші «Відгуки». */
function feedback_(d, now) {
  if (d.website) return out_({ ok: true });                       // пастка для ботів
  const course = clean_(d.course, 80), material = clean_(d.material, 160), topic = clean_(d.topic, 80), page = clean_(d.page, 300);
  const name = clean_(d.name, 120), group = clean_(d.group, 20), email = clean_(d.email, 120).toLowerCase();
  const rating = Math.min(5, num_(d.rating)), text = clean_(d.text, 6000, true);
  if (!course || !material) return err_('Невідомий матеріал.');
  if (text.trim().length < 20) return err_('Напишіть відгук щонайменше з 20 символів.');
  if (email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return err_('Перевірте email або залиште поле порожнім.');
  const cache = CacheService.getScriptCache(), who = 'fb:' + (email || norm_(name) || 'anon'), day = 'fb:day:' + Utilities.formatDate(now, 'Europe/Kiev', 'yyyyMMdd');
  const nWho = Number(cache.get(who) || 0), nDay = Number(cache.get(day) || 0);
  if (nWho >= 5 || nDay >= 300) return err_('Забагато відгуків за короткий час. Спробуйте пізніше.');
  cache.put(who, String(nWho + 1), 3600); cache.put(day, String(nDay + 1), 86400);
  sh_('Відгуки', ['Час', 'Курс', 'Матеріал', 'Тема', 'Оцінка', 'ПІБ', 'Група', 'Email', 'Відгук', 'Сторінка'])
    .appendRow([now, course, material, topic, rating || '', name, group, email, text, page]);
  const subject = '[Відгук · ' + course + '] ' + material + (topic ? ' · ' + topic : '') + (rating ? ' · ' + rating + '/5' : '') + (group ? ' · ' + group : '');
  const body = 'Курс: ' + course + '\nМатеріал: ' + material + '\nТема відгуку: ' + (topic || '—') + '\nОцінка: ' + (rating ? rating + ' / 5' : '—') +
    '\nВід: ' + (name || 'анонімно') + (group ? ', ' + group : '') + (email ? ', ' + email : '') + '\nЧас: ' + fmt_(now) + '\nСторінка: ' + (page || '—') + '\n\n' + text + '\n';
  const msg = { to: NOTIFY_EMAIL, subject: subject, body: body };
  if (email) msg.replyTo = email;
  MailApp.sendEmail(msg);
  return out_({ ok: true });
}

function roster_(course, name, group, email) {
  const sh = book_().getSheetByName(rosterName_(course));
  if (!sh) return 'off';
  const v = sh.getDataRange().getValues().slice(1).filter(r => String(r[0]).trim());
  if (!v.length) return 'off';
  for (const r of v) if (norm_(r[0]) === norm_(name) && String(r[1]).trim() === group) {
    if (String(r[2]).trim() && String(r[2]).trim().toLowerCase() !== email) return 'no';
    return 'ok';
  }
  return 'no';
}
function sendCode_(ckey, email, name, title, now) {
  const sh = sh_(CODES, ['Ключ', 'Хеш коду', 'Діє до, мс', 'Спроб', 'Надіслано кодів', 'Вікно з, мс']), v = sh.getDataRange().getValues();
  let i = v.findIndex((r, k) => k > 0 && r[0] === ckey);
  let sends = 0, win = now.getTime();
  if (i > 0 && now.getTime() - tsr_(v[i][5]) < 3600000) { sends = Number(v[i][4]); win = tsr_(v[i][5]); }
  if (sends >= CODE_MAX_SENDS) return err_('Забагато запитів коду. Спробуйте пізніше або зверніться до викладача.');
  const code = String(100000 + rand_(900000));
  const rec = [ckey, hash_(ckey + ':' + code), tsw_(now.getTime() + CODE_TTL_MIN * 60000), 0, sends + 1, tsw_(win)];
  if (i > 0) sh.getRange(i + 1, 1, 1, 6).setValues([rec]); else sh.appendRow(rec);
  MailApp.sendEmail({ to: email, subject: title + ': код для складання — ' + code,
    body: name + ', ваш код: ' + code + '\nДіє ' + CODE_TTL_MIN + ' хвилин. Нікому його не передавайте.\nЯкщо ви не запитували код, просто проігноруйте цей лист.' });
  return out_({ ok: true, status: 'code-sent' });
}
function checkCode_(ckey, code, now) {
  const sh = sh_(CODES, ['Ключ', 'Хеш коду', 'Діє до, мс', 'Спроб', 'Надіслано кодів', 'Вікно з, мс']), v = sh.getDataRange().getValues();
  const i = v.findIndex((r, k) => k > 0 && r[0] === ckey);
  if (i < 1 || !v[i][1]) return 'Спершу отримайте код на email.';
  if (Number(v[i][3]) >= CODE_MAX_TRIES) return 'Забагато невдалих спроб. Отримайте новий код.';
  if (!(tsr_(v[i][2]) > now.getTime())) return 'Код прострочено. Отримайте новий.';
  if (hash_(ckey + ':' + code.trim()) !== v[i][1]) { sh.getRange(i + 1, 4).setValue(Number(v[i][3]) + 1); return 'Неправильний код.'; }
  sh.getRange(i + 1, 2, 1, 3).setValues([['', v[i][2], 0]]);
  return true;
}
function similarity_(rows, idx, a) {
  const grams = s => { const w = String(s).toLowerCase().replace(/[^\p{L}\p{N}\s]/gu, ' ').split(/\s+/).filter(Boolean), g = new Set();
    for (let i = 0; i + 2 < w.length; i++) g.add(w[i] + ' ' + w[i + 1] + ' ' + w[i + 2]); return g; };
  const mine = a.map(grams); let best = 0, who = '';
  for (let r = 1; r < rows.length; r++) {
    if (r === idx || !rows[r][C['Надіслано']]) continue;
    for (let j = 0; j < 6; j++) {
      const other = grams(rows[r][C['Відповідь 1'] + j]);
      mine.forEach(g => { if (g.size < 15 || other.size < 15) return; let inter = 0; g.forEach(x => { if (other.has(x)) inter++; });
        const s = inter / (g.size + other.size - inter); if (s > best) { best = s; who = rows[r][C['ПІБ']] + ' (' + rows[r][C['Група']] + ')'; } });
    }
  }
  return { max: best, who: who, text: best ? Math.round(best * 100) + ' %' + (who ? ' — ' + who : '') : '0 %' };
}
function receipt_(exam, email, ticket, when, a) {
  const secret = PropertiesService.getScriptProperties().getProperty('SECRET') || 'prvpz';
  return hash_(secret + '|' + exam + '|' + email + '|' + ticket + '|' + when.toISOString() + '|' + a.join('\u241e')).slice(0, 10).toUpperCase();
}
function book_() {
  const p = PropertiesService.getScriptProperties(), id = p.getProperty('SHEET_ID') || SHEET_ID;
  const ss = id ? SpreadsheetApp.openById(id) : SpreadsheetApp.getActiveSpreadsheet();
  if (p.getProperty('TZ_SET') !== ss.getId()) { ss.setSpreadsheetTimeZone('Europe/Kiev'); p.setProperty('TZ_SET', ss.getId()); }
  return ss;
}
function sh_(name, head) {
  const ss = book_();
  let sh = ss.getSheetByName(name);
  if (!sh) { sh = ss.insertSheet(name); sh.appendRow(head); sh.setFrozenRows(1); }
  return sh;
}
function hash_(s) { return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, s, Utilities.Charset.UTF_8).map(b => ((b + 256) % 256).toString(16).padStart(2, '0')).join(''); }
function norm_(s) { return String(s).toLowerCase().replace(/[’'`ʼ]/g, '').replace(/ё/g, 'е').replace(/\s+/g, ' ').trim(); }
function num_(x) { x = Number(x); return isFinite(x) && x >= 0 ? Math.round(x) : 0; }
function rand_(n) { return parseInt(Utilities.getUuid().replace(/-/g, '').slice(0, 8), 16) % n; }
function clean_(s, max, multi) { s = String(s == null ? '' : s); s = multi ? s.replace(/\r/g, '') : s.replace(/\s+/g, ' ').trim(); s = s.replace(/^[=+\-@]/, "'$&"); return s.slice(0, max); }
function err_(m) { return out_({ ok: false, error: m }); }
function fmt_(d) { return Utilities.formatDate(d, 'Europe/Kiev', 'dd.MM.yyyy HH:mm'); }
function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
