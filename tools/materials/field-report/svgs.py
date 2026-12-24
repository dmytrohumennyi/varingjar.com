"""Editorial SVG figures for the field report (UK/EN/DE), in the style of the lecture figures."""
import html
import pathlib
import sys

OUT = pathlib.Path(sys.argv[1])
INK, FILL, MUTED, BG = "#1a1a1a", "#f4f4f0", "#8a8a8a", "#ffffff"
FONT = "IBM Plex Sans, Helvetica, Arial, sans-serif"


def esc(s):
    return html.escape(s, quote=True)


FS = 1.2  # font scale: figures are shown at ~870 px, so labels need to be larger than in a 1200 px drawing


def text(x, y, lines, size=13, weight=400, anchor="middle", fill=INK, lh=None):
    size = round(size * FS, 1)
    lh = lh * FS if lh else None
    if isinstance(lines, str):
        lines = [lines]
    lh = lh or size * 1.3
    y0 = y - (len(lines) - 1) * lh / 2
    return "".join(
        f'<text x="{x:.1f}" y="{y0 + i * lh + size * 0.35:.1f}" text-anchor="{anchor}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{esc(t)}</text>' for i, t in enumerate(lines))


def box(x, y, w, h, title, sub=None, fill=FILL, dash=False):
    d = ' stroke-dasharray="5 4"' if dash else ""
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="1.4"{d}/>'
    if sub:
        s += text(x + w / 2, y + h / 2 - 10, title, 13, 600)
        s += text(x + w / 2, y + h / 2 + 12, sub, 12, 400)
    else:
        s += text(x + w / 2, y + h / 2, title, 13, 600)
    return s


def arrow(x1, y1, x2, y2, color=INK, dash=False):
    d = ' stroke-dasharray="5 4"' if dash else ""
    m = "a" if color == INK else "r"
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.5"{d} marker-end="url(#{m})"/>'


def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">\n'
            f'<title>{esc(label)}</title>\n'
            f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
            f'<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker></defs>\n'
            f'<rect width="{w}" height="{h}" fill="{BG}"/>\n<g font-family="{FONT}" fill="{INK}">\n{body}\n</g>\n</svg>\n')


T = {
 'uk': dict(
   chain_label='Ланцюжок постачання і зсув поїздки на три тижні',
   chain_title='Послідовний ланцюжок: затримка будь-якої ланки зсуває все, що після неї',
   comp=('Компоненти', ['США та Європа']), pcb=('Плати', ['виготовлення й монтаж', 'Китай']),
   mech=('Механіка', ['вендор, креслення', 'команди']), integ=('Інтеграція й тест', ['команда']),
   trip=('Поїздка', ['до замовника']),
   plan='план ≈ 22.11', fact='факт 12.12', slip='≈ 3 тижні зсуву', buf='запас часу закладали — і його з’їли',
   nov='листопад', dec='грудень',
   route_label='Маршрут поїздки: своє авто до Кракова, далі оренда',
   route_title='Київ — Краків — захід Німеччини (схема не в масштабі)',
   nodes=[(['Київ'], 'старт 12.12'), (['траса', 'через Житомир'], ''), (['Львів'], 'ночівля'), (['Краківець–', 'Корчова'], 'кордон'),
          (['Краків'], 'ночівля'), (['аеропорт', 'Краків'], 'пересадка'), (['Дрезден'], ''), (['захід', 'Німеччини'], 'замовник')],
   own='своє авто', rent='орендоване авто', back='назад — тим самим шляхом',
   lad_label='Драбина першого ввімкнення нового зразка',
   lad_title='Перше ввімкнення: наступний крок — лише після успіху попереднього',
   steps=[['Аналіз схеми,', 'плати й механіки'], ['Візуальний', 'огляд'], ['Перевірка', 'за схемами'],
          ['Живлення по вузлах,', 'малий струм'], ['Тепловізор,', 'струм ↑ поступово'], ['Функціональне', 'навантаження']],
   risk='ризик знижують до того, як додати струм', manual='усе вручну, кожен роз’єм окремо', bad='«Давай, вмикай усе одразу»'),
 'en': dict(
   chain_label='Supply chain and the three-week slip of the trip',
   chain_title='A sequential chain: a delay at any link shifts everything after it',
   comp=('Components', ['USA and Europe']), pcb=('PCBs', ['fabrication & assembly', 'China']),
   mech=('Mechanics', ['vendor, team’s', 'drawings']), integ=('Integration & test', ['team']),
   trip=('Trip', ['to the customer']),
   plan='plan ≈ 22 Nov', fact='actual 12 Dec', slip='≈ 3-week slip', buf='a reserve was planned — and eaten',
   nov='November', dec='December',
   route_label='Trip route: own car to Kraków, rental car after that',
   route_title='Kyiv — Kraków — western Germany (not to scale)',
   nodes=[(['Kyiv'], 'start 12 Dec'), (['Zhytomyr', 'highway'], ''), (['Lviv'], 'overnight'), (['Krakovets–', 'Korczowa'], 'border'),
          (['Kraków'], 'overnight'), (['Kraków', 'Airport'], 'car switch'), (['Dresden'], ''), (['western', 'Germany'], 'customer')],
   own='own car', rent='rental car', back='back — the same way',
   lad_label='The power-on ladder for a new sample',
   lad_title='First power-on: the next step only after the previous one succeeded',
   steps=[['Analyse schematic,', 'PCB, mechanics'], ['Visual', 'inspection'], ['Check against', 'schematics'],
          ['Power each node,', 'low current limit'], ['Thermal camera,', 'current ↑ gradually'], ['Functional', 'load']],
   risk='risk is reduced before current is added', manual='all by hand, every connector separately', bad='“Come on, switch it all on”'),
 'de': dict(
   chain_label='Lieferkette und drei Wochen Verzug der Reise',
   chain_title='Eine sequenzielle Kette: Verzug an einem Glied verschiebt alles danach',
   comp=('Bauteile', ['USA und Europa']), pcb=('Leiterplatten', ['Fertigung & Bestückung', 'China']),
   mech=('Mechanik', ['Lieferant, Zeichnungen', 'des Teams']), integ=('Integration & Test', ['Team']),
   trip=('Reise', ['zum Kunden']),
   plan='Plan ≈ 22.11.', fact='Ist 12.12.', slip='≈ 3 Wochen Verzug', buf='Reserve eingeplant — und aufgebraucht',
   nov='November', dec='Dezember',
   route_label='Reiseroute: eigenes Auto bis Krakau, danach Mietwagen',
   route_title='Kyjiw — Krakau — Westdeutschland (nicht maßstabsgetreu)',
   nodes=[(['Kyjiw'], 'Start 12.12.'), (['Schytomyr-', 'Fernstraße'], ''), (['Lwiw'], 'Übernachtung'), (['Krakowez–', 'Korczowa'], 'Grenze'),
          (['Krakau'], 'Übernachtung'), (['Flughafen', 'Krakau'], 'Autowechsel'), (['Dresden'], ''), (['West-', 'deutschland'], 'Kunde')],
   own='eigenes Auto', rent='Mietwagen', back='zurück — derselbe Weg',
   lad_label='Die Einschaltleiter für ein neues Muster',
   lad_title='Erstes Einschalten: der nächste Schritt erst nach Erfolg des vorherigen',
   steps=[['Schaltplan, Platine,', 'Mechanik prüfen'], ['Sicht-', 'prüfung'], ['Prüfung nach', 'Schaltplan'],
          ['Jede Baugruppe,', 'niedriger Strom'], ['Wärmebild,', 'Strom ↑ schrittweise'], ['Funktions-', 'last']],
   risk='Risiko senken, bevor mehr Strom kommt', manual='alles von Hand, jeder Stecker einzeln', bad='„Los, schalt alles auf einmal ein“'),
}


def chain(t):
    W, H = 1200, 470
    b = text(40, 34, t['chain_title'], 16, 600, 'start')
    bw, bh = 200, 78
    b += box(40, 70, bw, bh, t['comp'][0], t['comp'][1])
    b += box(330, 70, bw, bh + 10, t['pcb'][0], t['pcb'][1])
    b += box(330, 190, bw, bh + 10, t['mech'][0], t['mech'][1])
    b += box(640, 130, bw, bh, t['integ'][0], t['integ'][1])
    b += box(930, 130, 230, bh, t['trip'][0], t['trip'][1], fill=BG, dash=True)
    b += arrow(240, 109, 328, 114)
    b += arrow(530, 114, 638, 160)
    b += arrow(530, 234, 638, 186)
    b += arrow(840, 169, 928, 169)
    # timeline
    y = 360
    x0, x1 = 60, 1140
    b += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="1.4"/>'
    # Nov 1 .. Dec 31 => 61 days
    def X(day):  # day 1..61
        return x0 + (x1 - x0) * (day - 1) / 60
    for d in (1, 31):
        b += f'<line x1="{X(d):.1f}" y1="{y-6}" x2="{X(d):.1f}" y2="{y+6}" stroke="{INK}" stroke-width="1.2"/>'
    b += text(X(1) + 4, y + 22, t['nov'], 12, 400, 'start', MUTED)
    b += text(X(31) + 4, y + 22, t['dec'], 12, 400, 'start', MUTED)
    xp, xf = X(22), X(42)
    b += f'<rect x="{xp:.1f}" y="{y-16}" width="{xf-xp:.1f}" height="32" fill="{FILL}" stroke="none"/>'
    b += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="1.4"/>'
    b += f'<circle cx="{xp:.1f}" cy="{y}" r="6" fill="{BG}" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<circle cx="{xf:.1f}" cy="{y}" r="6" fill="{INK}"/>'
    b += text(xp, y - 30, t['plan'], 13, 600)
    b += text(xf, y - 30, t['fact'], 13, 600)
    b += f'<path d="M{xp:.1f},{y+28} L{xp:.1f},{y+36} L{xf:.1f},{y+36} L{xf:.1f},{y+28}" fill="none" stroke="{INK}" stroke-width="1.2"/>'
    b += text((xp + xf) / 2, y + 54, t['slip'], 13, 600)
    b += text((xp + xf) / 2, y + 74, t['buf'], 12, 400, 'middle', MUTED)
    return svg(W, H, t['chain_label'], b)


def route(t):
    W, H = 1200, 360
    b = text(40, 34, t['route_title'], 16, 600, 'start')
    n = len(t['nodes'])
    x0, x1, y = 80, 1120, 150
    xs = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
    b += f'<line x1="{xs[0]:.1f}" y1="{y}" x2="{xs[5]:.1f}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="{xs[5]:.1f}" y1="{y}" x2="{xs[-1]:.1f}" y2="{y}" stroke="{INK}" stroke-width="3" stroke-dasharray="9 6"/>'
    for i, (x, (name, note)) in enumerate(zip(xs, t['nodes'])):
        major = note != ''
        r = 9 if major else 5
        fill = INK if i in (0, n - 1) else BG
        b += f'<circle cx="{x:.1f}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
        b += text(x, y - 42, name, 13, 600 if major else 400, lh=16)
        if note:
            b += text(x, y + 30, note, 12, 400, 'middle', MUTED)
    # legend bars
    yb = 240
    b += f'<line x1="{xs[0]:.1f}" y1="{yb}" x2="{xs[5]:.1f}" y2="{yb}" stroke="{INK}" stroke-width="3"/>'
    b += text((xs[0] + xs[5]) / 2, yb + 22, t['own'], 13, 600)
    b += f'<line x1="{xs[5]:.1f}" y1="{yb}" x2="{xs[-1]:.1f}" y2="{yb}" stroke="{INK}" stroke-width="3" stroke-dasharray="9 6"/>'
    b += text((xs[5] + xs[-1]) / 2, yb + 22, t['rent'], 13, 600)
    b += arrow(xs[-1], 300, xs[0], 300, MUTED, dash=True)
    b += text((xs[0] + xs[-1]) / 2, 322, t['back'], 12, 400, 'middle', MUTED)
    return svg(W, H, t['route_label'], b)


def ladder(t):
    W, H = 1200, 470
    b = text(40, 34, t['lad_title'], 16, 600, 'start')
    n = len(t['steps'])
    sw, sh, x0, ybase = 175, 46, 50, 400
    for i, lines in enumerate(t['steps']):
        x = x0 + i * (sw + 8)
        top = ybase - (i + 1) * sh - 40
        h = ybase - top
        b += f'<rect x="{x}" y="{top}" width="{sw}" height="{h}" fill="{FILL}" stroke="{INK}" stroke-width="1.4"/>'
        b += f'<circle cx="{x + 22}" cy="{top + 22}" r="13" fill="{INK}"/>'
        b += text(x + 22, top + 22, str(i + 1), 13, 600, 'middle', BG)
        b += text(x + sw / 2, top + 64, lines, 12.5, 600, lh=16)
    b += f'<line x1="{x0}" y1="{ybase}" x2="{x0 + n*(sw+8) - 8}" y2="{ybase}" stroke="{INK}" stroke-width="1.4"/>'
    b += text(x0, ybase + 26, t['risk'], 13, 600, 'start')
    b += text(x0 + n * (sw + 8) - 8, ybase + 26, t['manual'], 12, 400, 'end', MUTED)
    # the "don't" shortcut
    xe = x0 + (n - 1) * (sw + 8) + sw / 2
    b += f'<path d="M{x0 + 60},{ybase - 70} C{x0 + 300},{90} {xe - 260},{70} {xe - 30},{ybase - (n) * sh - 50}" fill="none" stroke="{MUTED}" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#r)"/>'
    b += text(x0 + 310, 92, '✕  ' + t['bad'], 13, 400, 'start', MUTED)
    return svg(W, H, t['lad_label'], b)


OUT.mkdir(parents=True, exist_ok=True)
for lang, t in T.items():
    (OUT / f'fr-vendor-chain-{lang}.svg').write_text(chain(t), encoding='utf-8')
    (OUT / f'fr-route-{lang}.svg').write_text(route(t), encoding='utf-8')
    (OUT / f'fr-bringup-{lang}.svg').write_text(ladder(t), encoding='utf-8')
print('svgs ok')
