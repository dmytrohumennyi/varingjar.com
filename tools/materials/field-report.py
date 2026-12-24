#!/usr/bin/env python3
"""Field report "Звіт із бізнес-поїздки до замовника" (course ПРВПЗ), EN/UK/DE, in the site's SX layout.

    python3 tools/materials/field-report.py

Texts: tools/materials/fr_content_{uk,en,de}.py (one dict per language).
Line art and charts: tools/materials/field-report/art.py (inline SVG, classes from assets/css/vj-sx.css).
The long text version stays in tools/materials/field-report/uk.md and is published as source-notes/FR-2026-12.md.
The feedback form posts to the same Apps Script backend as the exam (action "feedback");
the email subject is generated automatically: [Відгук · ПРВПЗ] <material> · <topic> · <rating>/5 · <group>.
"""
import re, json, html, hashlib, pathlib, sys, importlib
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / 'tools/materials'))
sys.path.insert(0, str(ROOT / 'tools/materials/field-report'))
import art
COURSE_DIR = 'teaching/embedded-software-engineering'
FILE = 'field-report.html'
SHELL = 'lecture-19.html'
COURSE = 'ПРВПЗ'
MATERIAL = 'Звіт із бізнес-поїздки до замовника'
SOURCE_NOTE = 'source-notes/FR-2026-12.md'
CSS = (ROOT / 'tools/exams/assets/exam.css').read_text(encoding='utf-8')
TOPICS = ['Загальне враження', 'Зміст', 'Корисність для практики', 'Подача й оформлення', 'Що хочу побачити в матеріалі', 'Інше']
FJ = {
 'uk': (dict(closed='Форма відгуків тимчасово недоступна.', topic='Тема відгуку', topics=TOPICS, rating='Оцінка (необов’язково)', name='ПІБ (необов’язково)',
     group='Група (необов’язково)', email='Email (необов’язково — якщо чекаєте на відповідь)', text='Відгук', textPh='Що було корисним, чого бракує, що варто змінити…', send='Надіслати відгук'),
        dict(short='Напишіть відгук щонайменше з 20 символів.', sending='Надсилаємо…', done='Дякуємо! Відгук надіслано викладачеві.', fail='Не вдалося надіслати. Спробуйте ще раз.')),
 'en': (dict(closed='The feedback form is temporarily unavailable.', topic='Feedback topic', topics=['General impression', 'Content', 'Usefulness for practice', 'Presentation and design', 'What I want to see in the material', 'Other'],
     rating='Rating (optional)', name='Full name (optional)', group='Group (optional)', email='Email (optional — if you expect a reply)', text='Feedback',
     textPh='What was useful, what is missing, what should change…', send='Send feedback'),
        dict(short='Write at least 20 characters.', sending='Sending…', done='Thank you! Your feedback was sent to the lecturer.', fail='Could not send. Please try again.')),
 'de': (dict(closed='Das Feedbackformular ist vorübergehend nicht verfügbar.', topic='Thema', topics=['Gesamteindruck', 'Inhalt', 'Nutzen für die Praxis', 'Darstellung und Gestaltung', 'Was ich im Material sehen möchte', 'Sonstiges'],
     rating='Bewertung (optional)', name='Name (optional)', group='Gruppe (optional)', email='E-Mail (optional – wenn Sie eine Antwort erwarten)', text='Feedback',
     textPh='Was war nützlich, was fehlt, was sollte sich ändern…', send='Feedback senden'),
        dict(short='Schreiben Sie mindestens 20 Zeichen.', sending='Wird gesendet…', done='Danke! Ihr Feedback wurde an den Dozenten gesendet.', fail='Senden fehlgeschlagen. Bitte erneut versuchen.')),
}


def esc(s): return html.escape(s, quote=True)
def tx(s): return html.escape(s, quote=False)

def form(F, JS, up, ver):
    topics = ''.join(f'<option value="{esc(v)}">{esc(lbl)}</option>' for v, lbl in zip(TOPICS, F['topics']))
    stars = ''.join(f'<label class="fb-star"><input type="radio" name="fb-rating" value="{i}"/> {i}</label>' for i in range(1, 6))
    groups = ''.join(f'<option>{g}</option>' for g in ['—', 'ТВ-41', 'ТВ-42', 'ТВ-43'])
    i18n = json.dumps(JS, ensure_ascii=False).replace('</', '<\\/')
    return (f'<div class="draw"><p id="fb-closed" class="ex-note" hidden>{F["closed"]}</p>'
            f'<form id="fb" data-course="{esc(COURSE)}" data-material="{esc(MATERIAL)}" novalidate><div class="row">'
            f'<label>{F["topic"]}<select id="fb-topic">{topics}</select></label>'
            f'<label>{F["name"]}<input id="fb-name" type="text" maxlength="120"/></label>'
            f'<label>{F["group"]}<select id="fb-group">{groups}</select></label>'
            f'<label>{F["email"]}<input id="fb-email" type="email" maxlength="120"/></label></div>'
            f'<fieldset class="fb-rating"><legend>{F["rating"]}</legend>{stars}</fieldset>'
            f'<label class="ex-q"><span>{F["text"]}</span><textarea id="fb-text" rows="7" maxlength="6000" placeholder="{esc(F["textPh"])}"></textarea></label>'
            f'<input id="fb-website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px"/>'
            f'<div class="btns"><button type="submit" class="primary" id="fb-send">{F["send"]}</button></div><p id="fb-msg" class="ex-msg" aria-live="polite"></p></form></div>'
            f'<script type="application/json" id="fb-i18n">{i18n}</script><script src="{up}assets/js/exam-config.js?v={ver}"></script><script defer src="{up}assets/js/feedback-client.js?v={ver}"></script>')

ver = hashlib.sha1((ROOT / 'assets/js/feedback-client.js').read_bytes() + (ROOT / 'assets/js/exam-config.js').read_bytes()).hexdigest()[:10]
EXTRA = '.fb-rating{border:none;padding:0;margin:14px 0 0;display:flex;gap:16px;flex-wrap:wrap;align-items:center}.fb-rating legend{float:left;margin-right:12px;opacity:.8}.draw label.fb-star{flex-direction:row;align-items:center;gap:6px;text-transform:none;letter-spacing:normal}'

FR_CSS = """
.fr .sx-split .sx-copy p+p{margin-top:0!important}
.fr-hero{padding:9vh 0 8vh!important}
.fr-hero .sx-fig svg{width:100%}
html:is(:root,#vj) body.sx-page .fr .fr-quote{font-family:var(--vj-display)!important;font-size:clamp(1.5rem,1rem + 1.6vw,2.4rem)!important;line-height:1.15!important;color:#fff!important;max-width:22ch!important;text-transform:none!important}
html:is(:root,#vj) body.sx-page .fr .fr-quote::before{content:"«";color:var(--vj-accent)}
html:is(:root,#vj) body.sx-page .fr .fr-quote::after{content:"»";color:var(--vj-accent)}
.fr details.fr-more{border-top:1px solid var(--vj-rule);padding-top:14px;max-width:52ch}
.fr details.fr-more summary{cursor:pointer;font-family:var(--vj-sans);font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;color:var(--vj-muted);list-style:none}
.fr details.fr-more summary::-webkit-details-marker{display:none}
.fr details.fr-more summary::before{content:"+ ";color:var(--vj-accent)}
.fr details.fr-more[open] summary::before{content:"− "}
html:is(:root,#vj) body.sx-page .fr details.fr-more p{margin-top:12px!important;font-size:.95rem!important}
html:is(:root,#vj) body.sx-page .fr a:not(.sx-btn):not(.sx-card){color:#fff;text-decoration:none;border-bottom:1px solid var(--vj-accent)}
html:is(:root,#vj) body.sx-page .fr .sx-news a{border-bottom:1px solid var(--vj-rule)}
.fr .sx-steps p a{border-bottom-color:var(--vj-rule-strong)}
.fr-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.fr-grid3{grid-template-columns:repeat(3,minmax(0,1fr))}
.fr-rule{border:1px solid var(--vj-rule);background:var(--vj-surface);padding:22px;display:grid;gap:12px;align-content:start}
.fr-rule .fr-ico{width:44px;height:44px}
.fr-rule .n{font-family:var(--vj-mono);font-size:.78rem;color:var(--vj-accent)}
html:is(:root,#vj) body.sx-page .fr .fr-rule h3{font-size:1rem!important;line-height:1.25!important}
html:is(:root,#vj) body.sx-page .fr .fr-rule p{font-size:.92rem!important}
.fr-big{border:1px solid var(--vj-accent);padding:22px;display:grid;gap:12px;align-content:center;background:var(--vj-accent-soft)}
.fr-big b{font-family:var(--vj-display);font-weight:500;font-size:clamp(3.2rem,2rem + 4vw,5.6rem);line-height:1;color:#fff}
.fr-notes{margin-top:6vh;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6vw}
.fr-sub{font-family:var(--vj-sans);font-size:.74rem;letter-spacing:.24em;text-transform:uppercase;color:var(--vj-muted);margin:0 0 14px}
.fr-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6vw;margin-top:8vh}
.fr-three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4vw;margin-top:8vh}
.fr-blk{display:grid;gap:14px;align-content:start}
.fr-blk h3 span{color:var(--vj-accent);margin-right:8px}
.fr-fig{margin:6vh 0 0}
.fr-fig figcaption{margin-top:14px;font-family:var(--vj-sans);font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;color:var(--vj-muted);line-height:1.6}
.fr-list{list-style:none;margin:0;padding:0;border-top:1px solid var(--vj-rule-strong)}
.fr-list li{padding:14px 0;border-bottom:1px solid var(--vj-rule);font-family:var(--vj-sans);color:#e6e7e9;line-height:1.5}
.fr-list li::before{content:"→ ";color:var(--vj-accent)}
.fr-check{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:6vh}
.fr-check fieldset{border:1px solid var(--vj-rule);margin:0;padding:18px 20px 12px;background:var(--vj-surface)}
.fr-check legend{font-family:var(--vj-mono);font-size:.8rem;color:var(--vj-accent);padding:0 6px}
.fr-check label{display:flex;gap:12px;align-items:flex-start;padding:9px 0;border-bottom:1px solid var(--vj-rule);font-family:var(--vj-sans);font-size:.95rem;color:#e6e7e9;line-height:1.45;cursor:pointer}
.fr-check label:last-child{border-bottom:0}
.fr-check input{margin-top:3px;accent-color:#8cc49a;width:16px;height:16px;flex:none}
.fr-check input:checked+span{color:var(--vj-muted);text-decoration:line-through}
.fr-progress{font-family:var(--vj-mono);color:var(--vj-accent);font-size:.9rem}
.fr-form{margin-top:5vh;max-width:980px}
.fr-form .draw{background:var(--vj-surface)}
.fr-src{margin-top:26px}
.fr-gap{margin-top:8vh}
.fr .fr-half .tx{font-size:19px}.fr .fr-half .tx.sm{font-size:17px}.fr .fr-half .tx.xs{font-size:15px}.fr .fr-half .tx.up{font-size:14px}
@media (min-width:901px){.fr-hero .sx-wrap{grid-template-columns:minmax(0,.85fr) minmax(0,1.25fr)!important}}
.fr-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
@media (max-width:760px){.fr-scroll>svg{min-width:640px}.fr-scroll.fr-narrow>svg{min-width:520px}.fr-scroll{padding-bottom:6px}}
html:is(:root,#vj) body.sx-page .fr #lesson h2{font-size:clamp(1.6rem,1rem + 1.7vw,2.6rem)!important;max-width:18ch!important}
html:is(:root,#vj) body.sx-page .fr .fr-check label{text-transform:none!important;letter-spacing:normal!important;font-size:.95rem!important}
.fr .fr-hotel .sx-spec .r{grid-template-columns:1fr;gap:4px}
.fr .fr-hotel .sx-spec .k{font-family:var(--vj-sans);font-size:.68rem;letter-spacing:.18em;text-transform:uppercase;color:var(--vj-muted)}
.fr .fr-spec-left .v{text-align:left}
.fr .fr-spec-left .r{grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr)}
@media (max-width:1100px){.fr-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.fr-check{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:900px){.fr-notes,.fr-two,.fr-three,.fr-grid3{grid-template-columns:1fr;gap:40px}}
@media (max-width:560px){.fr-grid,.fr-check{grid-template-columns:1fr}.fr .sx-steps{grid-template-columns:1fr!important}.fr .sx-steps>div{padding-left:0!important;border-left:0!important;border-top:1px solid var(--vj-rule)}}
"""

REVEAL = ('<script>(function(){var els=document.querySelectorAll(".sx-reveal");if(!("IntersectionObserver" in window)){els.forEach(function(e){e.classList.add("sx-in")});return;}'
          'var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("sx-in");io.unobserve(e.target);}})},{rootMargin:"0px 0px -10% 0px"});'
          'els.forEach(function(e){io.observe(e)});})();</script>')
CHECK_JS = ('<script>(function(){var K="vj-fr-checklist-v1",st={};try{st=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){}'
            'var bx=document.querySelectorAll(".fr-check input"),out=document.getElementById("fr-progress");'
            'function upd(){var n=0;bx.forEach(function(b){if(b.checked)n++});if(out)out.textContent=n+" / "+bx.length;}'
            'bx.forEach(function(b){b.checked=!!st[b.dataset.k];b.addEventListener("change",function(){st[b.dataset.k]=b.checked;try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}upd();});});upd();})();</script>')


def stats(rows):
    return '<section class="sx-stats"><div class="sx-wrap">' + ''.join(f'<div class="s"><b>{a}</b><span>{tx(b)}</span></div>' for a, b in rows) + '</div></section>'


def ps(lst):
    return ''.join(f'<p>{p}</p>' for p in lst)


def more(title, body):
    return f'<details class="fr-more"><summary>{tx(title)}</summary><p>{body}</p></details>'


def page(c, up):
    a = c['art']
    h = []
    # hero with the route map
    h.append(f'<section class="sx-split fr-hero"><div class="sx-wrap"><div class="sx-copy"><span class="sx-eyebrow"><b>+</b>{tx(c["eyebrow"])}</span>'
             f'<h1>{tx(c["h1"])}</h1><p>{tx(c["lead"])}</p><div class="sx-actions"><a class="sx-btn sx-primary" href="#delay">{tx(c["btn_read"])}</a>'
             f'<a class="sx-btn" href="#checklist">{tx(c["btn_check"])}</a></div><p class="sx-note">{tx(c["nda"])}</p></div>'
             f'<figure class="sx-fig"><div class="fr-scroll fr-narrow">{art.route_map(a)}</div><figcaption>{tx(c["map_cap"])}</figcaption></figure></div></section>')
    h.append(stats(c['stats1']))
    # diary chart
    h.append(f'<section class="sx-wide"><div class="sx-wrap sx-reveal"><div class="sx-head"><h2>{tx(c["diary_h"])}</h2><p>{tx(c["diary_p"])}</p></div><div class="fr-scroll">{art.diary(a)}</div></div></section>')
    # 01 vendors
    h.append(f'<section class="sx-split" id="delay"><div class="sx-wrap"><figure class="sx-fig sx-reveal"><div class="fr-scroll fr-narrow">{art.slip(a)}</div></figure>'
             f'<div class="sx-copy sx-reveal"><span class="sx-eyebrow">{tx(c["s1_eye"])}</span><h2>{tx(c["s1_h"])}</h2>{ps(c["s1_p"])}'
             f'<p class="fr-quote">{tx(c["s1_quote"])}</p><p class="sx-note">{tx(c["s1_quote_note"])}</p>{more(c["s1_more_t"], c["s1_more"])}</div></div></section>')
    # 02 road
    stops = ''.join(f'<div><i>{tx(p)}</i><b>{tx(t)}</b><p>{d}</p></div>' for p, t, d in c['stops'])
    h.append(f'<section class="sx-wide" id="route"><div class="sx-wrap"><div class="sx-head sx-reveal"><div class="sx-copy"><span class="sx-eyebrow">{tx(c["s2_eye"])}</span><h2>{tx(c["s2_h"])}</h2></div><p>{tx(c["s2_p"])}</p></div>'
             f'<div class="sx-steps sx-reveal" style="--n:5">{stops}</div>'
             f'<div class="fr-two sx-reveal"><figure class="sx-fig"><div class="fr-scroll fr-narrow">{art.legs(a)}</div><figcaption>{tx(c["legs_note"])}</figcaption></figure>'
             f'<div class="fr-blk"><h3>{tx(c["why_h"])}</h3><p>{tx(c["why_p"])}</p><h3>{tx(c["pace_h"])}</h3><p>{tx(c["pace_p"])}</p><h3>{tx(c["border_h"])}</h3><p>{c["border_p"]}</p></div></div></div></section>')
    # 03 rental
    rules = ''.join(f'<div class="fr-rule">{art.icon(ic)}<span class="n">{i+1:02d}</span><h3>{tx(t)}</h3><p>{tx(d)}</p></div>' for i, (ic, t, d) in enumerate(c['rules']))
    rules += f'<div class="fr-big"><b>{tx(c["s3_big"])}</b><p>{tx(c["s3_big_t"])}</p></div>'
    notes = ''.join(f'<p class="sx-note">{n}</p>' for n in c['s3_notes'])
    h.append(f'<section class="sx-wide" id="car"><div class="sx-wrap"><div class="sx-head sx-reveal"><div class="sx-copy"><span class="sx-eyebrow">{tx(c["s3_eye"])}</span><h2>{tx(c["s3_h"])}</h2></div><p>{tx(c["s3_p"])}</p></div>'
             f'<div class="fr-grid sx-reveal">{rules}</div><div class="fr-notes sx-reveal"><div><p class="fr-sub">{tx(c["notes_t"])}</p>{notes}</div></div></div></section>')
    # 04 boot
    items = ''.join(f'<div class="r"><div class="k">{tx(k)}</div><div class="v">{tx(v)}</div></div>' for k, v in c['items'])
    h.append(f'<section class="sx-split rev" id="pack"><div class="sx-wrap"><figure class="sx-fig sx-reveal">{art.boot(a)}</figure>'
             f'<div class="sx-copy sx-reveal"><span class="sx-eyebrow">{tx(c["s4_eye"])}</span><h2>{tx(c["s4_h"])}</h2><p>{tx(c["s4_p"])}</p>'
             f'<div class="sx-spec fr-spec-left">{items}</div>{more(c["s4_more_t"], c["s4_more"])}</div></div></section>')
    # 05 Germany
    hotels = ''.join(f'<div class="sx-card fr-hotel"><div class="t"><span class="n">{i+1:02d}</span><h3>{tx(n)}</h3><div class="sx-spec">'
                     + ''.join(f'<div class="r"><div class="k">{tx(k)}</div><div class="v">{tx(v)}</div></div>' for k, v in rows)
                     + '</div></div></div>' for i, (n, rows) in enumerate(c['hotels']))
    smalls = ''.join(f'<div class="fr-rule"><h3>{tx(t)}</h3><p>{tx(d)}</p></div>' for t, d in c['smalls'])
    trio = ''.join(f'<div class="fr-blk"><h3><span>→</span>{tx(t)}</h3><p>{tx(d)}</p></div>' for t, d in c['trio'])
    h.append(f'<section class="sx-split" id="hotels"><div class="sx-wrap"><figure class="sx-fig sx-reveal">{art.village(a)}</figure>'
             f'<div class="sx-copy sx-reveal"><span class="sx-eyebrow">{tx(c["s5_eye"])}</span><h2>{tx(c["s5_h"])}</h2><p>{tx(c["s5_p"])}</p></div></div></section>'
             f'<section class="sx-wide"><div class="sx-wrap"><div class="sx-cards sx-reveal" style="--n:3">{hotels}</div>'
             f'<div class="fr-gap"><p class="fr-sub">{tx(c["smalls_h"])}</p></div><div class="fr-grid fr-grid3 sx-reveal">{smalls}</div>'
             f'<div class="fr-three sx-reveal">{trio}</div></div></section>')
    # 06 at the customer's
    ladder = ''.join(f'<div><i>{i+1:02d}</i><b>{tx(t)}</b><p>{tx(d)}</p></div>' for i, (t, d) in enumerate(c['ladder']))
    fix = ''.join(f'<div class="fr-blk"><h3><span>{"↯" if i == 0 else "⚙"}</span>{tx(t)}</h3><p>{tx(d)}</p></div>' for i, (t, d) in enumerate(c['fix']))
    h.append(f'<section class="sx-wide" id="site"><div class="sx-wrap"><div class="sx-head sx-reveal"><div class="sx-copy"><span class="sx-eyebrow">{tx(c["s6_eye"])}</span><h2>{tx(c["s6_h"])}</h2></div><p>{tx(c["s6_p"])}</p></div></div></section>')
    h.append(stats(c['stats2']))
    h.append(f'<section class="sx-wide"><div class="sx-wrap"><p class="fr-sub sx-reveal">{tx(c["ladder_h"])}</p><div class="sx-steps sx-reveal" style="--n:6">{ladder}</div>'
             f'<p class="sx-note" style="margin-top:18px!important">{tx(c["ladder_note"])}</p>'
             f'<div class="fr-two sx-reveal">{fix}</div>'
             f'<figure class="fr-fig sx-reveal"><div class="fr-scroll">{art.tension(a)}</div></figure>'
             f'<div class="fr-two sx-reveal"><div class="fr-blk"><h3>{tx(c["panic_h"])}</h3><p>{tx(c["panic_p"])}</p></div><div class="fr-blk"><h3>{tx(c["result_h"])}</h3><p>{tx(c["result_p"])}</p></div></div></div></section>')
    h.append(f'<section class="sx-split" id="lesson"><div class="sx-wrap"><div class="sx-copy sx-reveal"><h2>{tx(c["lesson_h"])}</h2>{ps(c["lesson_p"])}</div>'
             f'<figure class="sx-fig sx-reveal"><div class="fr-scroll fr-narrow">{art.stages(a)}</div></figure></div></section>')
    # 07 conclusions
    team = ''.join(f'<li>{tx(t)}</li>' for t in c['team'])
    h.append(f'<section class="sx-wide" id="after"><div class="sx-wrap"><div class="sx-head sx-reveal"><div class="sx-copy"><span class="sx-eyebrow">{tx(c["s7_eye"])}</span><h2>{tx(c["s7_h"])}</h2></div><ul class="fr-list">{team}</ul></div>'
             f'<div class="fr-two sx-reveal"><div class="fr-blk"><h3>{tx(c["mgmt_h"])}</h3><p>{c["mgmt_p"]}</p></div><figure class="sx-fig"><div class="fr-scroll fr-narrow">{art.mix(a)}</div></figure></div>'
             f'<div class="fr-two sx-reveal"><div class="fr-blk"><h3>{tx(c["biz_h"])}</h3><p>{tx(c["biz_p"])}</p><h3 style="margin-top:20px!important">{tx(c["hr_h"])}</h3><p>{tx(c["hr_p"])}</p></div><figure class="sx-fig"><div class="fr-scroll fr-narrow">{art.customs(a)}</div></figure></div></div></section>')
    # checklist
    k = 0; groups = []
    for when, items_ in c['chk']:
        rows = []
        for it in items_:
            k += 1
            rows.append(f'<label><input type="checkbox" data-k="c{k}"/><span>{tx(it)}</span></label>')
        groups.append(f'<fieldset><legend>{tx(when)}</legend>{"".join(rows)}</fieldset>')
    h.append(f'<section class="sx-wide" id="checklist"><div class="sx-wrap"><div class="sx-head sx-reveal"><h2>{tx(c["chk_h"])}</h2><div class="sx-copy"><p>{tx(c["chk_p"])}</p><span class="fr-progress" id="fr-progress"></span></div></div>'
             f'<div class="fr-check">{"".join(groups)}</div></div></section>')
    # course links
    rows = ''.join(f'<a href="{href}"><span class="d">{tx(d)}</span><span class="h">{tx(t)}</span><span class="k">{tx(kk)}</span></a>' for d, t, kk, href in c['course'])
    h.append(f'<section class="sx-wide" id="course"><div class="sx-wrap sx-reveal"><p class="sx-spec-title">{tx(c["course_h"])}</p><div class="sx-news">{rows}</div></div></section>')
    # feedback
    F, JS = FJ[c['lang']]
    h.append(f'<section class="sx-wide" id="feedback"><div class="sx-wrap"><div class="sx-head"><h2>{tx(c["fb_h"])}</h2><p>{tx(c["fb_p"])}</p></div>'
             f'<div class="assess fr-form">{form(F, JS, up, ver)}</div></div></section>')
    btns = ''.join(f'<a class="sx-btn{" sx-primary" if i == 0 else ""}" href="{href}">{tx(t)}</a>' for i, (t, href) in enumerate(c['close_btns']))
    h.append(f'<section class="sx-close"><div class="sx-wrap sx-copy sx-reveal"><h2>{tx(c["close_h"])}</h2><div class="sx-actions">{btns}</div>'
             f'<p class="sx-note fr-src"><a href="{up}{COURSE_DIR}/{SOURCE_NOTE}">{tx(c["md"])}</a></p></div></section>')
    return '<main class="sx fr">' + ''.join(h) + REVEAL + CHECK_JS + '</main>'


for lang in ('uk', 'en', 'de'):
    c = importlib.import_module(f'fr_content_{lang}').C
    d = ROOT / c['prefix'] / COURSE_DIR
    up = '../' * len(pathlib.Path(c['prefix'] + COURSE_DIR).parts)
    tpl = (d / SHELL).read_text(encoding='utf-8')
    head, rest = tpl.split('<main>', 1); _, foot = rest.split('</main>', 1)
    old_title = re.search(r'<title>(.*?) — Væringjar II</title>', head).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', head).group(1)
    head = head.replace(old_title, tx(c['title'])).replace(old_desc, esc(c['desc'])).replace(SHELL, FILE)
    m = re.search(r'<link href="([^"]*?)vj-theme\.css[^"]*" rel="stylesheet"/>', head)
    head = head.replace(m.group(0), m.group(0) + f'<link href="{m.group(1)}vj-sx.css?v=20261219-sx1" rel="stylesheet"/>')
    head = re.sub(r'<body class="[^"]*">', '<body class="sx-page site-page teaching-page strict-template-v1 strict-template-v2">', head)
    head = head.replace('</head>', f'<style id="exam-style">{CSS}{EXTRA}</style><style id="fr-style">{FR_CSS}</style></head>')
    (d / FILE).write_text(head + page(c, up) + foot, encoding='utf-8')
    print('page', d / FILE)

md = (ROOT / 'tools/materials/field-report/uk.md').read_text(encoding='utf-8')
md = re.sub(r'@@FIG (.*?) \| (.*?) \| (.*?)@@', lambda m: f'![{m.group(2).strip()}](../../../assets/img/{COURSE_DIR}/{m.group(1).strip()}-uk.svg)\n\n*{m.group(3).strip()}*', md, flags=re.S)
(ROOT / COURSE_DIR / SOURCE_NOTE).write_text('# ' + MATERIAL + '\n\n' + md, encoding='utf-8')
print('note', SOURCE_NOTE)
