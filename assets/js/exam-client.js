/* Væringjar II — electronic exam client (generic, multi-course).
 * Markup: <div id="exam" data-exam="<session-id>" data-src="<path to assets/data/exams/<id>.json>"> … </div>
 * Strings: <script type="application/json" id="exam-i18n">{…}</script>
 * Backend: window.VJ_EXAM_ENDPOINT (assets/js/exam-config.js) — Google Apps Script web app.
 * Guide: tools/exams/README.md
 */
(function () {
  var nav = document.querySelector('.ex-tabs');
  if (nav) {
    document.documentElement.classList.add('js-tabs');
    var tabs = nav.querySelectorAll('.ex-tab'), panels = document.querySelectorAll('.ex-panel');
    var show = function (a, scroll) {
      var found = false;
      Array.prototype.forEach.call(panels, function (p) { var on = p.dataset.anchor === a || !!p.querySelector('[id="' + a + '"]'); if (on && !found) { found = p.dataset.anchor; } });
      if (!found) found = panels[0].dataset.anchor;
      Array.prototype.forEach.call(panels, function (p) { p.classList.toggle('on', p.dataset.anchor === found); });
      Array.prototype.forEach.call(tabs, function (t) { t.setAttribute('aria-selected', t.getAttribute('href') === '#' + found ? 'true' : 'false'); });
      var el = a && a !== found ? document.getElementById(a) : null;
      if (el && el.tagName === 'DETAILS') el.open = true;
      if (scroll) (el || nav).scrollIntoView({ block: 'start' });
    };
    nav.addEventListener('click', function (e) { var t = e.target.closest('.ex-tab'); if (!t) return; e.preventDefault(); var a = t.getAttribute('href').slice(1); history.replaceState(null, '', '#' + a); show(a, true); });
    window.addEventListener('hashchange', function () { show(location.hash.slice(1), true); });
    document.addEventListener('click', function (e) { var a = e.target.closest('a[href^="#"]'); if (!a || a.classList.contains('ex-tab')) return; var id = a.getAttribute('href').slice(1); if (id && document.getElementById(id) && !a.closest('.ex-panel.on [id="' + id + '"]')) { show(id, true); } });
    show(location.hash.slice(1), !!location.hash);
  }
  var tools = document.querySelector('.tk-tools');
  if (tools) tools.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    var all = document.querySelectorAll('details.ticket');
    if (b.dataset.tk === 'print') { Array.prototype.forEach.call(all, function (d) { d.open = true; }); window.print(); return; }
    Array.prototype.forEach.call(all, function (d) { d.open = b.dataset.tk === 'open'; });
  });
  window.addEventListener('beforeprint', function () { Array.prototype.forEach.call(document.querySelectorAll('details.ticket'), function (d) { d.open = true; }); });
})();
(function () {
  var root = document.getElementById('exam');
  if (!root) return;
  var T = JSON.parse(document.getElementById('exam-i18n').textContent);
  var EXAM = root.dataset.exam, EP = (window.VJ_EXAM_ENDPOINT || '').trim(), TK = null, PTS = null, ignore = false;
  function $(i) { return document.getElementById(i); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function msg(s, err) { var m = $('ex-msg'); m.innerHTML = s || ''; m.className = 'ex-msg' + (err ? ' ex-err' : ''); }
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function fmt(d) { return new Date(d).toLocaleString(T.loc); }
  function api(p) {
    p.exam = EXAM;
    return fetch(EP, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(p) }).then(function (r) { return r.json(); });
  }
  fetch(root.dataset.src, { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (d) { TK = d.tickets; PTS = d.points; }).catch(function () {});
  if (!EP) { $('ex-closed').hidden = false; $('ex-start').hidden = true; }

  var who = null, st = null, timer = null, meta = null;
  function details() {
    var name = $('ex-name').value.trim(), email = $('ex-email').value.trim().toLowerCase(), group = $('ex-group').value;
    if (name.split(/\s+/).length < 2) { msg(T.needName, 1); return null; }
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { msg(T.needEmail, 1); return null; }
    if (!$('ex-honest').checked) { msg(T.needHonest, 1); return null; }
    return { name: name, group: group, email: email };
  }
  function lockForm(on) { ['ex-name', 'ex-email', 'ex-group', 'ex-honest'].forEach(function (i) { $(i).disabled = on; }); }
  $('ex-start').addEventListener('submit', function (ev) {
    ev.preventDefault(); if (!EP) return;
    var d = details(); if (!d) return;
    $('ex-go').disabled = true; msg('…');
    api({ action: 'code', name: d.name, group: d.group, email: d.email }).then(function (r) {
      $('ex-go').disabled = false;
      if (!r.ok) { msg(esc(r.error || T.fail), 1); return; }
      if (r.status === 'submitted') { msg(T.already.replace('{t}', fmt(r.submittedAt)), 1); return; }
      who = d; lockForm(true); $('ex-step2').hidden = false; $('ex-go').hidden = true; $('ex-code').focus();
      msg(T.codeSent.replace('{e}', esc(d.email)));
    }).catch(function () { $('ex-go').disabled = false; msg(T.net, 1); });
  });
  $('ex-again').addEventListener('click', function () { who = null; lockForm(false); $('ex-step2').hidden = true; $('ex-go').hidden = false; msg(''); });
  $('ex-open').addEventListener('click', function () {
    var code = $('ex-code').value.replace(/\D/g, '');
    if (code.length !== 6) { msg(T.needCode, 1); return; }
    if (!TK) { msg(T.net, 1); return; }
    $('ex-open').disabled = true; msg(T.drawing);
    api({ action: 'start', name: who.name, group: who.group, email: who.email, code: code }).then(function (r) {
      $('ex-open').disabled = false;
      if (!r.ok) { msg(esc(r.error || T.fail), 1); return; }
      if (r.status === 'submitted') { msg(T.already.replace('{t}', fmt(r.submittedAt)), 1); return; }
      st = { ticket: r.ticket, token: r.token, deadline: r.deadline, issuedAt: r.issuedAt };
      msg(r.status === 'existing' ? T.existing.replace('{t}', fmt(r.issuedAt)) : '');
      render();
    }).catch(function () { $('ex-open').disabled = false; msg(T.net, 1); });
  });

  function key(k) { return 'vjExam:' + EXAM + ':' + who.email + ':' + st.ticket + ':' + k; }
  function saveMeta() { ls(key('meta'), JSON.stringify(meta)); }
  function render() {
    var t = TK[st.ticket - 1], d = {};
    try { d = JSON.parse(ls(key('draft')) || '{}'); } catch (e) {}
    try { meta = JSON.parse(ls(key('meta')) || 'null'); } catch (e) {}
    meta = meta || { blur: 0, away: 0, paste: 0, copy: 0, typed: 0 };
    $('ex-start').hidden = true;
    var h = '<div class="big">' + T.ticket + ' ' + t.n + '</div><p><strong>' + esc(who.name) + '</strong> · ' + esc(who.group) + ' · ' + esc(who.email) +
      '<br/>' + T.issued + ': ' + fmt(st.issuedAt) + ' · ' + T.deadline + ': <strong>' + fmt(st.deadline) + '</strong> · ' + T.left + ': <span class="timer" id="ex-timer"></span></p>' +
      '<p class="ex-warn">' + T.integrity + '</p>';
    t.q.forEach(function (q, i) {
      h += '<label class="ex-q"><span><strong>' + (i + 1) + '.</strong> ' + esc(q.t) + ' <span class="tk-pts">' + PTS.theory_each + '</span></span><textarea data-i="' + i + '" rows="6" maxlength="8000" spellcheck="true">' + esc(d['a' + i] || '') + '</textarea></label>';
    });
    h += '<label class="ex-q"><span><strong>' + T.prac + ': ' + esc(t.p.h) + '.</strong> ' + esc(t.p.t) + ' <span class="tk-pts">' + PTS.practical + '</span></span><textarea data-i="' + t.q.length + '" rows="12" maxlength="12000">' + esc(d['a' + t.q.length] || '') + '</textarea></label>';
    h += '<label class="ex-q"><span>' + T.link + '</span><input type="url" id="ex-link" maxlength="500" placeholder="https://drive.google.com/…" value="' + esc(d.link || '') + '"/></label>';
    h += '<p class="ex-warn">' + T.once + '</p><div class="btns"><button type="button" class="primary" id="ex-send">' + T.send + '</button></div><p id="ex-toast" class="ex-small" aria-live="polite"></p>';
    $('ex-ticket').innerHTML = h; $('ex-ticket').hidden = false;
    Array.prototype.forEach.call(document.querySelectorAll('#ex-ticket textarea'), function (el) {
      el.addEventListener('input', function (e) { if (e.inputType === 'insertText' || e.inputType === 'insertLineBreak' || e.inputType === 'insertCompositionText') { meta.typed += (e.data ? e.data.length : 1); saveMeta(); } draft(); });
      ['paste', 'drop'].forEach(function (ev) { el.addEventListener(ev, function (e) { e.preventDefault(); meta.paste++; saveMeta(); $('ex-toast').textContent = T.pasteBlocked; }); });
    });
    $('ex-link').addEventListener('input', draft);
    $('ex-send').onclick = send;
    tick(); clearInterval(timer); timer = setInterval(tick, 1000);
    root.scrollIntoView({ behavior: 'smooth' });
  }
  var awaySince = null;
  function away() { if (!st || !meta || ignore) return; if (document.hidden || !document.hasFocus()) { if (awaySince === null) { awaySince = Date.now(); meta.blur++; saveMeta(); } } }
  function back() { if (awaySince !== null && meta) { meta.away += (Date.now() - awaySince) / 1000; awaySince = null; saveMeta(); } }
  document.addEventListener('visibilitychange', function () { document.hidden ? away() : back(); });
  window.addEventListener('blur', away); window.addEventListener('focus', back);
  document.addEventListener('copy', function () { if (st && meta) { meta.copy++; saveMeta(); } });
  document.addEventListener('cut', function () { if (st && meta) { meta.copy++; saveMeta(); } });
  function draft() {
    var d = {}; Array.prototype.forEach.call(document.querySelectorAll('#ex-ticket textarea'), function (el) { d['a' + el.dataset.i] = el.value; });
    d.link = $('ex-link').value; ls(key('draft'), JSON.stringify(d));
  }
  function tick() {
    var s = Math.round((new Date(st.deadline) - Date.now()) / 1000), el = $('ex-timer'); if (!el) return;
    if (s <= 0) { el.textContent = T.late; el.className = 'timer ex-err'; return; }
    el.textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
  }
  function send() {
    var a = []; Array.prototype.forEach.call(document.querySelectorAll('#ex-ticket textarea'), function (el) { a[+el.dataset.i] = el.value.trim(); });
    var empty = a.filter(function (x) { return !x; }).length;
    ignore = true; var ok = confirm((empty ? T.emptyWarn.replace('{n}', empty) + '\n\n' : '') + T.confirm); ignore = false; if (!ok) return;
    back();
    var b = $('ex-send'); b.disabled = true; msg(T.sending);
    api({ action: 'submit', name: who.name, group: who.group, email: who.email, ticket: st.ticket, token: st.token, answers: a, link: $('ex-link').value.trim(),
      meta: { blur: meta.blur, away: Math.round(meta.away), paste: meta.paste, copy: meta.copy, typed: meta.typed, ua: navigator.userAgent } }).then(function (r) {
      if (!r.ok) { b.disabled = false; msg(esc(r.error || T.fail), 1); return; }
      clearInterval(timer);
      try { localStorage.removeItem(key('draft')); localStorage.removeItem(key('meta')); } catch (e) {}
      st = null;
      $('ex-ticket').innerHTML = '<div class="big">✓</div><p>' + T.done.replace('{t}', fmt(r.receivedAt)) + (r.late ? ' ' + T.lateNote : '') + '</p><p>' + T.receipt + ': <strong class="timer">' + esc(r.receipt) + '</strong></p>';
      msg('');
    }).catch(function () { b.disabled = false; msg(T.net, 1); });
  }
})();
