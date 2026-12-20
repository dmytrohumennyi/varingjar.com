#!/usr/bin/env python3
"""Announcement page + feedback form for the additional material
"Звіт із бізнес-поїздки до замовника" (course ПРВПЗ), in EN/UK/DE.

    python3 tools/materials/field-report.py

When the material is ready, replace the "status" section text below (or the page body) and rebuild.
The feedback form posts to the same Apps Script backend as the exam (action "feedback");
the email subject is generated automatically: [Відгук · ПРВПЗ] <material> · <topic> · <rating>/5 · <group>.
"""
import re, json, html, hashlib, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
COURSE_DIR = 'teaching/embedded-software-engineering'
FILE = 'field-report.html'
SHELL = 'lecture-19.html'
COURSE = 'ПРВПЗ'
MATERIAL = 'Звіт із бізнес-поїздки до замовника'
CSS = (ROOT / 'tools/exams/assets/exam.css').read_text(encoding='utf-8')
TOPICS = ['Загальне враження', 'Зміст', 'Корисність для практики', 'Подача й оформлення', 'Що хочу побачити в матеріалі', 'Інше']

L = {
 'uk': dict(prefix='uk/', title='Звіт із бізнес-поїздки до замовника', eyebrow='Навчання / Додатковий матеріал',
   lead='Великий додатковий матеріал — звіт із бізнес-поїздки викладача до замовника, для самостійного вивчення. Зараз він готується.',
   badges=['готується', 'самостійне вивчення', 'поза білетами заліку'], back='Огляд курсу',
   body='''<h2>Що це буде</h2>
<p>Курс завершено. Цей матеріал — продовження для тих, хто хоче побачити, як теми курсу виглядають у реальній поїздці до замовника: звіт викладача з власної бізнес-поїздки.</p>
<ul><li><strong>Статус:</strong> матеріал готується. Щойно його буде опубліковано, він з’явиться на цій сторінці.</li>
<li><strong>Формат:</strong> для самостійного вивчення. До білетів поточного заліку матеріал не входить.</li></ul>
<h2 id="feedback">Ваш відгук</h2>
<p>Після ознайомлення з матеріалом — або вже зараз, якщо хочете підказати, що в ньому варто розібрати, — напишіть відгук. Він одразу надійде викладачеві на пошту.</p>''',
   f=dict(closed='Форма відгуків тимчасово недоступна.', topic='Тема відгуку', topics=TOPICS, rating='Оцінка (необов’язково)', name='ПІБ (необов’язково)',
     group='Група (необов’язково)', email='Email (необов’язково — якщо чекаєте на відповідь)', text='Відгук', textPh='Що було корисним, чого бракує, що варто змінити…', send='Надіслати відгук'),
   js=dict(short='Напишіть відгук щонайменше з 20 символів.', sending='Надсилаємо…', done='Дякуємо! Відгук надіслано викладачеві.', fail='Не вдалося надіслати. Спробуйте ще раз.')),
 'en': dict(prefix='', title='Report from a Business Trip to a Customer', eyebrow='Teaching / Additional material',
   lead='A large additional material — the lecturer’s report from a business trip to a customer, for independent study. It is being prepared now.',
   badges=['in preparation', 'independent study', 'not part of the exam tickets'], back='Course overview',
   body='''<h2>What it will be</h2>
<p>The course is complete. This material continues it for those who want to see how the course topics look on a real trip to a customer: the lecturer’s report from his own business trip.</p>
<ul><li><strong>Status:</strong> in preparation. Once published, it will appear on this page.</li>
<li><strong>Format:</strong> for independent study. It is not part of the current exam tickets.</li></ul>
<h2 id="feedback">Your feedback</h2>
<p>After reading the material — or right now, if you want to suggest what it should cover — leave feedback. It goes straight to the lecturer’s email.</p>''',
   f=dict(closed='The feedback form is temporarily unavailable.', topic='Feedback topic', topics=['General impression', 'Content', 'Usefulness for practice', 'Presentation and design', 'What I want to see in the material', 'Other'],
     rating='Rating (optional)', name='Full name (optional)', group='Group (optional)', email='Email (optional — if you expect a reply)', text='Feedback',
     textPh='What was useful, what is missing, what should change…', send='Send feedback'),
   js=dict(short='Write at least 20 characters.', sending='Sending…', done='Thank you! Your feedback was sent to the lecturer.', fail='Could not send. Please try again.')),
 'de': dict(prefix='de/', title='Bericht von einer Geschäftsreise zum Kunden', eyebrow='Lehre / Zusatzmaterial',
   lead='Ein umfangreiches Zusatzmaterial – der Bericht des Dozenten von einer Geschäftsreise zu einem Kunden, zum Selbststudium. Es wird gerade vorbereitet.',
   badges=['in Vorbereitung', 'Selbststudium', 'nicht Teil der Prüfungskarten'], back='Kursübersicht',
   body='''<h2>Was es sein wird</h2>
<p>Der Kurs ist abgeschlossen. Dieses Material setzt ihn für alle fort, die sehen möchten, wie die Kursthemen auf einer echten Reise zu einem Kunden aussehen: der Bericht des Dozenten von seiner eigenen Geschäftsreise.</p>
<ul><li><strong>Status:</strong> in Vorbereitung. Sobald es veröffentlicht ist, erscheint es auf dieser Seite.</li>
<li><strong>Format:</strong> zum Selbststudium. Es ist nicht Teil der aktuellen Prüfungskarten.</li></ul>
<h2 id="feedback">Ihr Feedback</h2>
<p>Nach dem Lesen – oder schon jetzt, wenn Sie vorschlagen möchten, was es behandeln sollte – geben Sie Feedback. Es geht direkt per E-Mail an den Dozenten.</p>''',
   f=dict(closed='Das Feedbackformular ist vorübergehend nicht verfügbar.', topic='Thema', topics=['Gesamteindruck', 'Inhalt', 'Nutzen für die Praxis', 'Darstellung und Gestaltung', 'Was ich im Material sehen möchte', 'Sonstiges'],
     rating='Bewertung (optional)', name='Name (optional)', group='Gruppe (optional)', email='E-Mail (optional – wenn Sie eine Antwort erwarten)', text='Feedback',
     textPh='Was war nützlich, was fehlt, was sollte sich ändern…', send='Feedback senden'),
   js=dict(short='Schreiben Sie mindestens 20 Zeichen.', sending='Wird gesendet…', done='Danke! Ihr Feedback wurde an den Dozenten gesendet.', fail='Senden fehlgeschlagen. Bitte erneut versuchen.')),
}

def esc(s): return html.escape(s, quote=True)

def form(c, up, ver):
    F = c['f']
    topics = ''.join(f'<option value="{esc(v)}">{esc(lbl)}</option>' for v, lbl in zip(TOPICS, F['topics']))
    stars = ''.join(f'<label class="fb-star"><input type="radio" name="fb-rating" value="{i}"/> {i}</label>' for i in range(1, 6))
    groups = ''.join(f'<option>{g}</option>' for g in ['—', 'ТВ-41', 'ТВ-42', 'ТВ-43'])
    i18n = json.dumps(c['js'], ensure_ascii=False).replace('</', '<\\/')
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
for lang, c in L.items():
    d = ROOT / c['prefix'] / COURSE_DIR
    up = '../' * len(pathlib.Path(c['prefix'] + COURSE_DIR).parts)
    tpl = (d / SHELL).read_text(encoding='utf-8')
    head, rest = tpl.split('<main>', 1); _, foot = rest.split('</main>', 1)
    old_title = re.search(r'<title>(.*?) — Væringjar II</title>', head).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', head).group(1)
    head = head.replace(old_title, html.escape(c['title'], quote=False)).replace(old_desc, esc(c['lead'])).replace(SHELL, FILE)
    head = head.replace('</head>', f'<style id="exam-style">{CSS}{EXTRA}</style></head>')
    badges = ''.join(f'<span>{html.escape(b)}</span>' for b in c['badges'])
    main = (f'<main><section class="page-hero reader-hero"><div class="container"><div class="eyebrow">{c["eyebrow"]}</div><h1>{html.escape(c["title"])}</h1>'
            f'<p class="lead reader-lead">{html.escape(c["lead"])}</p><div class="reader-badges">{badges}</div></div></section>'
            f'<section class="course-context-v3"><div class="container course-context-inner"><div class="course-breadcrumb">Embedded Software Engineering / {html.escape(c["eyebrow"].split(" / ")[-1]).upper()}</div>'
            f'<div class="course-context-nav"><a class="previous" href="index.html">{c["back"]}</a></div></div></section>'
            f'<section class="full-lecture-notes"><div class="container lecture-notes-shell"><article class="lecture-article lecture-notes-content assess" lang="{lang}">'
            f'{c["body"]}{form(c, up, ver)}</article></div></section></main>')
    (d / FILE).write_text(head + main + foot, encoding='utf-8')
    print('page', d / FILE)
