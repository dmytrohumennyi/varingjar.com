#!/usr/bin/env python3
"""Build an electronic exam session for varingjar.com.

    python3 tools/exams/build.py tools/exams/sessions/<session-id>.json [--force]

Reads the session config and its question bank, deals the tickets deterministically
(seeded), writes assets/data/exams/<session-id>.json (read by the page and by the
Apps Script backend) and renders the assessment page in every configured language.

Once a session is published its deck is frozen: the build refuses to change tickets
of an existing data file unless --force is given (never do that after the exam opened).
See tools/exams/README.md.
"""
import sys, json, random, re, html, pathlib, datetime, hashlib
import markdown  # pip install markdown

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

def load(p): return json.loads(pathlib.Path(p).read_text(encoding='utf-8'))
def esc(s): return html.escape(str(s), quote=False)

def deal(sess, bank):
    n = sess['tickets']; rng = random.Random(sess['seed'])
    blocks = bank['blocks']
    for b in blocks:
        if len(b['questions']) < n:
            sys.exit(f"Block {b['id']} has {len(b['questions'])} questions, need {n} for {n} unique tickets.")
    if len(bank['practical']) < n:
        sys.exit(f"Bank has {len(bank['practical'])} practical tasks, need {n}.")
    perms = {}
    for b in blocks:
        idx = list(range(len(b['questions']))); rng.shuffle(idx); perms[b['id']] = idx[:n]
    pidx = list(range(len(bank['practical']))); rng.shuffle(pidx)
    tickets = []
    for i in range(n):
        qs = [{'b': b['id'], 't': b['questions'][perms[b['id']][i]]['t'], 'l': b['questions'][perms[b['id']][i]]['lecture']} for b in blocks]
        p = bank['practical'][pidx[i]]
        tickets.append({'n': i + 1, 'q': qs, 'p': {'h': p['h'], 't': p['t'], 'l': p['lecture']}})
    return tickets

def data_file(sess, bank, tickets):
    pts = sess['points']; nb = len(bank['blocks'])
    return {
        'id': sess['id'], 'course': sess['course'], 'title': sess['title'],
        'points': {'theory_each': pts['theory_each'], 'practical': pts['practical'],
                   'value': pts['theory_each'] * nb + pts['practical'], 'pass': pts['pass'], 'max_total': pts['max_total']},
        'time_limit_min': sess['time_limit_min'], 'open_from': sess.get('open_from', ''), 'open_to': sess.get('open_to', ''),
        'allowed_domains': sess.get('allowed_domains', []), 'blocks': [b['title'] for b in bank['blocks']],
        'tickets': tickets,
    }

CSS = (HERE / 'assets' / 'exam.css').read_text(encoding='utf-8')

def form_html(F, groups):
    opts = ''.join(f'<option>{esc(g)}</option>' for g in groups)
    return f'''<div class="draw" id="exam" data-exam="__ID__" data-src="__SRC__">
<div id="ex-closed" class="ex-note" hidden>{F["closed"]}</div>
<form id="ex-start" autocomplete="on" novalidate>
<p style="margin-top:0">{F["startIntro"]}</p>
<div class="row">
<label>{F["name"]}<input id="ex-name" name="name" type="text" required maxlength="120" placeholder="{esc(F["namePh"])}"/></label>
<label>{F["group"]}<select id="ex-group" name="group">{opts}</select></label>
<label>{F["email"]}<input id="ex-email" name="email" type="email" required maxlength="120" placeholder="name@edu.kpi.ua"/></label>
</div>
<label class="chk" style="margin-top:12px"><input id="ex-honest" type="checkbox"/> {F["honest"]}</label>
<p class="ex-small">{F["privacy"]}</p>
<div class="btns"><button type="submit" class="primary" id="ex-go">{F["js"]["sendCode"]}</button></div>
<div id="ex-step2" hidden><div class="row" style="margin-top:12px"><label>{F["js"]["codeLbl"]}<input id="ex-code" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="000000"/></label></div>
<div class="btns"><button type="button" class="primary" id="ex-open">{F["js"]["open"]}</button><button type="button" id="ex-again">{F["js"]["again"]}</button></div></div>
</form>
<p id="ex-msg" class="ex-msg" aria-live="polite"></p>
<div id="ex-ticket" hidden></div>
</div>'''

def tickets_html(tickets, T, lecture_url, pts, c):
    out = [f'<div class="btns tk-tools no-print"><button type="button" data-tk="open">{c["expand"]}</button><button type="button" data-tk="close">{c["collapse"]}</button><button type="button" data-tk="print">{c["print"]}</button></div>']
    for t in tickets:
        lis = ''.join(f'<li>{esc(q["t"])} <a class="tk-ref" href="{lecture_url.format(n=q["l"])}">{T["lec"]} {q["l"]}</a> <span class="tk-pts">{pts["theory_each"]}</span></li>' for q in t['q'])
        p = t['p']
        out.append(f'<details class="ticket" id="ticket-{t["n"]}"><summary><span class="tk-n">{T["ticket"]} {t["n"]}</span><span class="tk-sum">{T["prac"]}: {esc(p["h"])}</span></summary><ol class="tk-q">{lis}</ol>'
                   f'<p class="tk-prac"><strong>{T["prac"]}: {esc(p["h"])}.</strong> {esc(p["t"])} <a class="tk-ref" href="{lecture_url.format(n=p["l"])}">{T["lec"]} {p["l"]}</a> <span class="tk-pts">{pts["practical"]}</span></p></details>')
    return '<div class="tickets">' + ''.join(out) + '</div>'

def subst(s, v):
    for k, x in v.items(): s = s.replace('{{' + k + '}}', str(x))
    return s

def render_pages(sess, bank, data):
    pg = sess['page']; src = HERE / pg['source']
    strings = load(src / 'strings.json')
    pts = data['points']
    V = {'TICKETS': sess['tickets'], 'TIME_LIMIT': sess['time_limit_min'], 'VALUE': pts['value'], 'Q_PTS': pts['theory_each'],
         'PRAC_PTS': pts['practical'], 'BLOCKS': len(bank['blocks']), 'THEORY_TOTAL': pts['theory_each'] * len(bank['blocks']),
         'MIN_SEM': pts['pass'] - pts['value'], 'PASS': pts['pass']}
    for lang, prefix in pg['langs'].items():
        c = json.loads(subst(json.dumps(strings[lang], ensure_ascii=False), V))
        d = ROOT / prefix / pg['dir']
        depth = len(pathlib.Path(prefix + pg['dir']).parts)
        up = '../' * depth
        md = subst((src / f'assess-{lang}.md').read_text(encoding='utf-8'), V)
        panels = {}
        for chunk in md.split('<!-- PANEL ')[1:]:
            name, txt = chunk.split('-->', 1)
            h = markdown.markdown(txt, extensions=['tables', 'attr_list'])
            h = h.replace('<table>', '<div class="table-scroll"><table>').replace('</table>', '</table></div>')
            panels[name.strip()] = h
        form = form_html(c['F'], sess.get('groups', [])).replace('__ID__', sess['id']).replace('__SRC__', f'{up}assets/data/exams/{sess["id"]}.json')
        ver = hashlib.sha1((ROOT / 'assets/js/exam-client.js').read_bytes() + (ROOT / 'assets/js/exam-config.js').read_bytes()).hexdigest()[:10]
        i18n = json.dumps(c['F']['js'], ensure_ascii=False).replace('</', '<\\/')
        scripts = (f'<script type="application/json" id="exam-i18n">{i18n}</script>'
                   f'<script src="{up}assets/js/exam-config.js?v={ver}"></script><script defer src="{up}assets/js/exam-client.js?v={ver}"></script>')
        panels['exam'] = panels['exam'].replace('<!-- TOOL -->', form)
        panels['tickets'] = panels['tickets'].replace('<!-- TICKETS -->', tickets_html(data['tickets'], c['T'], bank.get('lecture_url', '{n}'), pts, c))
        order = [('take-exam', 'exam'), ('rules', 'rules'), ('tickets', 'tickets')]
        tabs = ''.join(f'<a role="tab" class="ex-tab" href="#{a}" id="tab-{a}" aria-controls="panel-{a}">{esc(lbl)}</a>' for (a, _), lbl in zip(order, c['tabs']))
        body = (f'<nav class="ex-tabs no-print" role="tablist">{tabs}</nav>' +
                ''.join(f'<section class="ex-panel" role="tabpanel" id="panel-{a}" aria-labelledby="tab-{a}" data-anchor="{a}">{panels[k]}</section>' for a, k in order) + scripts)
        tpl = (d / pg['shell']).read_text(encoding='utf-8')
        head, rest = tpl.split('<main>', 1); _, foot = rest.split('</main>', 1)
        old_title = re.search(r'<title>(.*?) — Væringjar II</title>', head).group(1)
        old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', head).group(1)
        head = head.replace(old_title, esc(c['title'])).replace(old_desc, html.escape(c['lead'], quote=True))
        head = head.replace(pg['shell'], pg['file'])
        head = re.sub(r'<style id="exam-style">.*?</style>', '', head, flags=re.S).replace('</head>', f'<style id="exam-style">{CSS}</style></head>')
        badges = ''.join(f'<span>{esc(b)}</span>' for b in c['badges'])
        main = (f'<main><section class="page-hero reader-hero"><div class="container"><div class="eyebrow">{c["eyebrow"]}</div><h1>{esc(c["title"])}</h1>'
                f'<p class="lead reader-lead">{esc(c["lead"])}</p><div class="reader-badges">{badges}</div></div></section>'
                f'<section class="course-context-v3"><div class="container course-context-inner"><div class="course-breadcrumb">{esc(bank["title"].get(lang, sess["course"]))} / {c["crumbtail"]} · {esc(sess["id"])}</div>'
                f'<div class="course-context-nav"><a class="previous" href="index.html">{c["back"]}</a></div></div></section>'
                f'<section class="full-lecture-notes"><div class="container lecture-notes-shell"><article class="lecture-article lecture-notes-content assess" lang="{lang}">{body}</article></div></section></main>')
        (d / pg['file']).write_text(head + main + foot, encoding='utf-8')
        print('page', d / pg['file'])

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    sess = load(sys.argv[1]); force = '--force' in sys.argv
    bank = load(HERE / sess['bank'])
    if bank['course'] != sess['course']: sys.exit('Bank course does not match session course.')
    tickets = deal(sess, bank)
    out = ROOT / 'assets' / 'data' / 'exams' / f'{sess["id"]}.json'
    if out.exists():
        old = load(out)
        if old['tickets'] != tickets and not force:
            sys.exit(f'{out} already has a different deck. The deck of a published session is frozen; use a new session id, or --force before the exam opens.')
    data = data_file(sess, bank, tickets)
    data['generated'] = datetime.date.today().strftime('%Y%m%d')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    print('data', out)
    render_pages(sess, bank, data)

if __name__ == '__main__':
    main()
