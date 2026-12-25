"""Inline line-art SVG for the field report, in the site's SX style (classes from assets/css/vj-sx.css).

Every function takes a dict of labels for one language and returns an <svg class="sx-art"> string.
Geography: tools/materials/field-report/europe.json (country outlines, lon/lat), cut from
johan/world.geo.json (Natural Earth, public domain).
"""
import html
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def e(s):
    return html.escape(str(s), quote=True)


def T(x, y, s, cls="tx", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}"{extra}>{e(s)}</text>'


def svg(w, h, label, body, cls="sx-art"):
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" role="img" aria-label="{e(label)}" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')


# ---------------------------------------------------------------- map
LON0, LON1, LAT0, LAT1 = 3.6, 33.4, 47.4, 55.3
KX = math.cos(math.radians(51.3))
MW = 760
MS = MW / ((LON1 - LON0) * KX)
MH = round((LAT1 - LAT0) * MS)


def P(lon, lat):
    return ((lon - LON0) * KX * MS, (LAT1 - lat) * MS)


def route_map(t):
    geo = json.loads((HERE / 'europe.json').read_text())
    b = [f'<defs><clipPath id="fr-clip"><rect width="{MW}" height="{MH}"/></clipPath></defs><g clip-path="url(#fr-clip)">']
    for name, polys in geo.items():
        for ring in polys:
            pts = ' '.join(f'{x:.1f},{y:.1f}' for x, y in (P(lo, la) for lo, la in ring))
            b.append(f'<polygon points="{pts}" class="ln dim land"/>')
    b.append('</g>')
    for key, lon, lat in (('ua', 29.6, 48.6), ('pl', 19.2, 52.6), ('de', 10.0, 52.6), ('cz', 15.2, 49.75)):
        x, y = P(lon, lat)
        b.append(T(x, y, t['countries'][key], 'tx up c'))
    own = [(30.52, 50.45), (28.66, 50.25), (26.25, 50.62), (24.03, 49.84), (23.16, 49.96), (22.0, 50.04),
           (19.94, 50.06), (19.80, 50.08)]
    rent = [(19.80, 50.08), (19.02, 50.26), (17.04, 51.11), (14.99, 51.15), (13.74, 51.05), (12.37, 51.34),
            (11.03, 50.98), (9.48, 51.31), (7.6, 51.25)]
    pl = lambda pts: ' '.join(f'{x:.1f},{y:.1f}' for x, y in (P(*p) for p in pts))
    b.append(f'<polyline points="{pl(own)}" class="ln thick" style="stroke-linejoin:round"/>')
    b.append(f'<polyline points="{pl(rent)}" class="ac thick dash" style="stroke-linejoin:round"/>')
    cx, cy = P(7.4, 51.2)
    b.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="34" class="ac dash"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" class="acf"/>')
    for key, lon, lat, dx, dy, anchor in (('kyiv', 30.52, 50.45, 0, 24, 'c'), ('lviv', 24.03, 49.84, 6, 26, 'c'),
                                          ('border', 23.16, 49.96, 0, -14, 'c'), ('krakow', 19.94, 50.06, -4, 24, 'c'),
                                          ('dresden', 13.74, 51.05, 0, 26, 'c')):
        x, y = P(lon, lat)
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" class="ln box" style="stroke-width:1.6"/>')
        b.append(T(x + dx, y + dy, t['cities'][key], f'tx sm {anchor}'))
    b.append(T(cx, cy + 52, t['cities']['west'], 'tx sm c ac-t'))
    # legend
    ly = MH - 18
    b.append(f'<rect x="8" y="{ly-16}" width="370" height="30" class="land"/>')
    b.append(f'<line x1="18" y1="{ly}" x2="58" y2="{ly}" class="ln thick"/>' + T(66, ly + 5, t['own'], 'tx xs mt'))
    b.append(f'<line x1="230" y1="{ly}" x2="270" y2="{ly}" class="ac thick dash"/>' + T(278, ly + 5, t['rent'], 'tx xs mt'))
    return svg(MW, MH, t['map_label'], ''.join(b), 'sx-art fr-half')


# ---------------------------------------------------------------- plan vs fact (schematic)
def slip(t):
    """Plan vs actual as a schematic without a calendar: only the two known dates are marked."""
    W, H = 720, 326
    x0, x1 = 40, 690
    X = lambda u: x0 + (x1 - x0) * u / 100
    b = []
    def lane(y, segs, title):
        out = [T(x0, y - 14, title, 'tx up ac-t')]
        for a, z, kind, lab in segs:
            cls = {'v': 'bar', 'i': 'barw', 'b': 'soft', 't': 'acf'}[kind]
            out.append(f'<rect x="{X(a):.1f}" y="{y}" width="{X(z)-X(a):.1f}" height="34" class="{cls}"/>')
            if kind == 'b':
                out.append(f'<rect x="{X(a):.1f}" y="{y}" width="{X(z)-X(a):.1f}" height="34" class="ac dash" style="fill:none"/>')
            if lab:
                out.append(T((X(a) + X(z)) / 2, y + 23, lab, 'tx sm c ink' if kind in ('v', 't') else 'tx sm c'))
        return ''.join(out)
    b.append(lane(60, [(0, 38, 'v', t['vendors']), (38, 58, 'i', t['integ']), (58, 70, 'b', t['buffer']), (70, 74, 't', '')], t['plan']))
    b.append(lane(160, [(0, 62, 'v', t['vendors']), (62, 82, 'i', t['integ']), (96, 100, 't', '')], t['fact']))
    for u, y, lab in ((70, 60, t['d_plan']), (96, 160, t['d_fact'])):
        b.append(f'<line x1="{X(u):.1f}" y1="{y-6}" x2="{X(u):.1f}" y2="{y+40}" class="ac"/>' + T(X(u), y + 60, lab, 'tx c ac-t'))
    b.append(f'<path d="M{X(70):.1f},244 L{X(96):.1f},244" class="ac" marker-end="url(#fr-arr)"/>')
    b.append(T((X(70) + X(96)) / 2, 270, t['weeks3'], 'tx c'))
    for k, line in enumerate(t['slip_note'].split('|')):
        b.append(T(x0, 300 + k * 18, line, 'tx xs mt'))
    defs = '<defs><marker id="fr-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--vj-accent)"/></marker></defs>'
    return svg(W, H, t['slip_label'], defs + ''.join(b), 'sx-art fr-half')


# ---------------------------------------------------------------- legs (estimated km)
def legs(t):
    W, H = 720, 250
    data = [(540, False), (330, False), (480, True), (550, True)]
    x0, x1 = 230, 640
    k = (x1 - x0) / 600
    b = []
    for i, ((km, rent), lab) in enumerate(zip(data, t['legs'])):
        y = 20 + i * 48
        b.append(T(0, y + 16, lab, 'tx sm'))
        b.append(f'<rect x="{x0}" y="{y}" width="{km*k:.1f}" height="22" class="{"acf" if rent else "bar"}"/>')
        b.append(T(x0 + km * k + 8, y + 16, f'≈ {km} km' if t['lang'] != 'uk' else f'≈ {km} км', 'tx sm mt'))
    b.append(f'<line x1="{x0}" y1="12" x2="{x0}" y2="{20 + 4*48}" class="ln"/>')
    b.append(f'<rect x="0" y="{H-24}" width="16" height="12" class="bar"/>' + T(24, H - 13, t['own'], 'tx xs mt'))
    b.append(f'<rect x="170" y="{H-24}" width="16" height="12" class="acf"/>' + T(194, H - 13, t['rent'], 'tx xs mt'))
    return svg(W, H, t['legs_label'], ''.join(b), 'sx-art fr-half')


# ---------------------------------------------------------------- icons (48×48)
ICONS = {
    'vendor': '<rect x="3" y="12" width="10" height="10" class="ln"/><path d="M13 17 h5" class="ln"/><rect x="18" y="12" width="10" height="10" class="ln"/><path d="M28 17 h5" class="ln"/><rect x="33" y="12" width="10" height="10" class="ln dash"/><path d="M5 34 h36 M37 30 l4 4 l-4 4" class="ac"/>',
    'site': '<rect x="6" y="12" width="36" height="24" rx="2" class="ln"/><path d="M12 36 v6 M20 36 v6 M28 36 v6 M36 36 v6" class="ln"/><path d="M26 16 l-6 9 h7 l-6 9" class="ac"/>',
    'washer': '<circle cx="24" cy="24" r="16" class="ln"/><circle cx="24" cy="24" r="6" class="ln"/><path d="M10 38 L38 10" class="ac"/>',
    'talk': '<path d="M6 10 h24 v14 h-14 l-6 6 v-6 h-4 z" class="ln"/><path d="M20 28 h22 v12 h-4 v6 l-6 -6 h-12 z" class="ac"/>',
    'fine': '<rect x="10" y="6" width="28" height="36" rx="2" class="ln"/><path d="M30 17 a8 8 0 1 0 0 14 M16 22 h11 M16 26 h11" class="ac"/>',

    'park': '<rect x="8" y="6" width="32" height="36" rx="4" class="ln"/><path d="M19 34 V14 h8 a6 6 0 0 1 0 12 h-8" class="ln"/>',
    'card': '<rect x="5" y="12" width="38" height="25" rx="3" class="ln"/><line x1="5" y1="19" x2="43" y2="19" class="ln"/><line x1="10" y1="30" x2="22" y2="30" class="ac"/>',
    'pass': '<rect x="11" y="5" width="26" height="38" rx="2" class="ln"/><circle cx="24" cy="20" r="7" class="ln"/><line x1="16" y1="34" x2="32" y2="34" class="ln"/>',
    'border': '<circle cx="24" cy="24" r="17" class="ln"/><ellipse cx="24" cy="24" rx="7" ry="17" class="ln"/><line x1="7" y1="24" x2="41" y2="24" class="ln"/>',
    'back': '<path d="M14 36 V18 a8 8 0 0 1 16 0 v4" class="ln"/><path d="M24 18 l6 6 l6 -6" class="ac" transform="translate(0,4)"/>',
    'photo': '<rect x="5" y="14" width="38" height="25" rx="3" class="ln"/><circle cx="24" cy="26" r="7" class="ln"/><path d="M17 14 l3 -5 h8 l3 5" class="ln"/>',
    'phone': '<rect x="14" y="5" width="20" height="38" rx="3" class="ln"/><path d="M20 17 l8 7 l-4 4 v-15 l4 4 l-8 7" class="ac"/>',
}


def icon(name):
    return f'<svg class="sx-art fr-ico" viewBox="0 0 48 48" aria-hidden="true">{ICONS[name]}</svg>'


# ---------------------------------------------------------------- what is in the boot
def boot(t):
    W, H = 720, 380
    L = t['boot']
    b = ['<line x1="20" y1="330" x2="700" y2="330" class="ln dim"/>']
    # cup with steam
    b.append('<path d="M60 250 h70 v50 a22 22 0 0 1 -22 22 h-26 a22 22 0 0 1 -22 -22 z" class="ln"/>'
             '<path d="M130 262 h10 a14 14 0 0 1 0 28 h-10" class="ln"/>'
             '<path d="M80 236 q-8 -12 0 -24 q8 -12 0 -24 M104 236 q-8 -12 0 -24 q8 -12 0 -24" class="ac"/>')
    b.append(T(96, 352, L['cup'], 'tx sm c'))
    # coffee jar and tea box
    b.append('<rect x="170" y="210" width="60" height="110" rx="6" class="ln"/><rect x="164" y="198" width="72" height="16" rx="3" class="ln"/>'
             '<rect x="246" y="250" width="70" height="70" class="ln"/><path d="M262 250 v-14 h38 v14" class="ln dim"/>')
    b.append(T(200, 270, L['coffee'], 'tx xs c') + T(281, 290, L['tea'], 'tx xs c'))
    # bottle
    b.append('<path d="M350 320 v-110 q0 -18 12 -24 v-20 h16 v20 q12 6 12 24 v110 z" class="ln"/><line x1="350" y1="250" x2="390" y2="250" class="ac"/>')
    b.append(T(370, 352, L['bottle'], 'tx sm c'))
    # apple
    b.append('<path d="M430 290 q0 -40 30 -36 q14 3 20 3 q6 0 20 -3 q30 -4 30 36 q0 36 -30 40 q-10 1 -20 -3 q-10 4 -20 3 q-30 -4 -30 -40 z" class="ln"/>'
             '<path d="M480 256 q2 -18 16 -24" class="ln"/><path d="M482 246 q14 -14 26 -6 q-14 12 -26 6 z" class="ac"/>')
    b.append(T(480, 352, L['apple'], 'tx sm c'))
    # notebook + pen
    b.append('<rect x="560" y="210" width="90" height="112" rx="3" class="ln"/><line x1="575" y1="210" x2="575" y2="322" class="ln dim"/>'
             '<line x1="588" y1="238" x2="636" y2="238" class="ln dim"/><line x1="588" y1="256" x2="636" y2="256" class="ln dim"/><line x1="588" y1="274" x2="620" y2="274" class="ln dim"/>'
             '<path d="M664 214 l10 0 l0 96 l-5 12 l-5 -12 z" class="ac"/>')
    b.append(T(610, 352, L['notebook'], 'tx sm c'))
    # parts box + screws (upper row)
    b.append('<rect x="60" y="60" width="200" height="90" class="ln"/><line x1="126" y1="60" x2="126" y2="150" class="ln dim"/><line x1="193" y1="60" x2="193" y2="150" class="ln dim"/>'
             '<path d="M84 80 v40 M78 80 h12 M100 84 v36 M94 84 h12" class="ln"/><circle cx="160" cy="98" r="10" class="ln"/><circle cx="160" cy="98" r="4" class="ln"/>'
             '<path d="M215 120 h26 M215 100 h26 M228 88 v44" class="ac"/>')
    b.append(T(160, 176, L['parts'], 'tx sm c'))
    # screwdriver
    b.append('<path d="M300 110 h70 l10 -8 h10 v16 h-10 l-10 -8" class="ln"/><rect x="300" y="98" width="70" height="24" rx="10" class="ln"/><line x1="390" y1="110" x2="440" y2="110" class="ln thick"/>')
    b.append(T(370, 150, L['tools'], 'tx sm c'))
    # charger + holder
    b.append('<rect x="490" y="70" width="40" height="56" rx="6" class="ln"/><path d="M500 70 v-14 M520 70 v-14" class="ln"/>'
             '<path d="M510 126 q0 30 40 30 q40 0 40 -30 v-30" class="ln dim"/><rect x="574" y="56" width="34" height="56" rx="5" class="ln"/><path d="M566 84 h-10 v40 h70 v-40 h-10" class="ac"/>')
    b.append(T(560, 176, L['charger'], 'tx sm c'))
    return svg(W, H, t['boot_label'], ''.join(b), 'sx-art fr-half')


# ---------------------------------------------------------------- German village street
def village(t):
    W, H = 720, 360
    b = ['<line x1="0" y1="300" x2="720" y2="300" class="ln"/>']
    # house 1
    b.append('<path d="M60 300 v-110 l80 -60 l80 60 v110" class="ln"/><rect x="90" y="210" width="34" height="34" class="ln"/><rect x="156" y="210" width="34" height="34" class="ln"/>'
             '<rect x="122" y="252" width="34" height="48" class="ln"/><line x1="200" y1="140" x2="200" y2="108" class="ln"/><rect x="192" y="100" width="16" height="10" class="ln dim"/>')
    # garage with shelves
    b.append('<path d="M240 300 v-80 h120 v80" class="ln"/><rect x="252" y="236" width="96" height="64" class="ln dim"/>'
             '<line x1="262" y1="256" x2="338" y2="256" class="ac"/><line x1="262" y1="276" x2="338" y2="276" class="ac"/><rect x="270" y="244" width="12" height="12" class="ln"/><rect x="300" y="264" width="20" height="12" class="ln"/>')
    # car in the yard
    b.append('<path d="M392 290 v-18 q0 -8 8 -10 l24 -6 l18 -18 h44 l20 22 h14 q10 2 10 12 v18 z" class="ln"/><circle cx="420" cy="292" r="12" class="ln box"/><circle cx="496" cy="292" r="12" class="ln box"/>')
    # house 2 (smaller)
    b.append('<path d="M560 300 v-90 l60 -46 l60 46 v90" class="ln"/><rect x="584" y="222" width="28" height="28" class="ln"/><rect x="628" y="252" width="28" height="48" class="ln"/>')
    # tree
    b.append('<line x1="700" y1="300" x2="700" y2="240" class="ln"/><circle cx="700" cy="220" r="26" class="ln dim"/>')
    # low picket fence in front (accent)
    pick = ''.join(f'<path d="M{x} 300 v-26 l5 -6 l5 6 v26" class="ac"/>' for x in range(30, 380, 22))
    pick += ''.join(f'<path d="M{x} 300 v-26 l5 -6 l5 6 v26" class="ac"/>' for x in range(540, 720, 22))
    b.append(pick + '<line x1="24" y1="286" x2="384" y2="286" class="ac"/><line x1="534" y1="286" x2="720" y2="286" class="ac"/>')
    # labels
    L = t['village']
    b.append(T(140, 330, L['fence'], 'tx xs c mt') + T(300, 330, L['garage'], 'tx xs c mt') + T(450, 330, L['yard'], 'tx xs c mt') + T(620, 330, L['grass'], 'tx xs c mt'))
    return svg(W, H, t['village_label'], ''.join(b), 'sx-art fr-half')


# ---------------------------------------------------------------- tension curve at the customer's (illustrative)
def tension(t):
    W, H = 760, 330
    x0, x1, y0, y1 = 64, 706, 250, 40
    pts = [(0, .25), (1, .55), (2, .45), (3, .5), (4, .85), (5, .97), (6, .55), (7, .35), (8, .15)]
    X = lambda i: x0 + (x1 - x0) * i / 8
    Y = lambda v: y0 - (y0 - y1) * v
    d = 'M' + ' '.join(f'{X(i):.1f},{Y(v):.1f}' for i, v in pts)
    b = [f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" class="ln dim"/>', T(x0, 26, t['tension_axis'], 'tx up')]
    b.append(f'<path d="{d}" class="ac thick" style="stroke-linejoin:round"/>')
    for i, v in pts:
        b.append(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4" class="acf"/>')
    for i, lab in enumerate(t['tension_ev']):
        lines = lab.split('|')
        for j, ln in enumerate(lines):
            b.append(T(X(i), y0 + 22 + j * 15, ln, 'tx xs c'))
    b.append(T(x0, H - 6, t['tension_note'], 'tx xs mt'))
    return svg(W, H, t['tension_label'], ''.join(b))


# ---------------------------------------------------------------- stages: where we demonstrated vs where we should have
def stages(t):
    W, H = 720, 210
    b = []
    xs = [10, 260, 510]
    bw = 200
    for i, (x, lab) in enumerate(zip(xs, t['stages'])):
        cls = 'ln' if i != 1 else 'ln dash'
        b.append(f'<rect x="{x}" y="60" width="{bw}" height="64" class="box {cls}"/>' + T(x + bw / 2, 98, lab, 'tx sm c'))
        if i < 2:
            b.append(f'<line x1="{x+bw+2}" y1="92" x2="{xs[i+1]-4}" y2="92" class="ln dim" marker-end="url(#fr-arr2)"/>')
    b.append(T(xs[0] + bw / 2, 50, '✓', 'tx c ac-t') + T(xs[1] + bw / 2, 50, '✗', 'tx c'))
    b.append(f'<path d="M235 160 v-30" class="ac" marker-end="url(#fr-arr)"/>' + T(235, 184, t['shown_here'], 'tx xs c ac-t'))
    b.append(f'<path d="M485 160 v-30" class="ln" marker-end="url(#fr-arr2)"/>' + T(485, 184, t['should_here'], 'tx xs c'))
    defs = ('<defs><marker id="fr-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--vj-accent)"/></marker>'
            '<marker id="fr-arr2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--sx-hi)"/></marker></defs>')
    return svg(W, H, t['stages_label'], defs + ''.join(b), 'sx-art fr-half')


# ---------------------------------------------------------------- management mix
def mix(t):
    W, H = 720, 170
    b = [f'<line x1="40" y1="80" x2="680" y2="80" class="ln"/>',
         '<circle cx="40" cy="80" r="5" class="lnf"/><circle cx="680" cy="80" r="5" class="lnf"/>',
         T(40, 54, t['mix_l'], 'tx sm'), T(680, 54, t['mix_r'], 'tx sm r'),
         '<rect x="300" y="66" width="170" height="28" class="soft"/><rect x="300" y="66" width="170" height="28" class="ac"/>',
         T(385, 120, t['mix_m'], 'tx sm c ac-t'),
         T(40, 150, t['mix_lt'], 'tx xs mt'), T(680, 150, t['mix_rt'], 'tx xs mt r')]
    return svg(W, H, t['mix_label'], ''.join(b), 'sx-art fr-half')


# ---------------------------------------------------------------- customs: two borders in one hardware project
def customs(t):
    W, H = 720, 190
    xs = [20, 270, 520]
    b = []
    for x, lab in zip(xs, t['customs_boxes']):
        lines = lab.split('|')
        b.append(f'<rect x="{x}" y="50" width="180" height="70" class="box ln"/>')
        for j, ln in enumerate(lines):
            b.append(T(x + 90, 82 + j * 17 - (len(lines) - 1) * 8, ln, 'tx sm c'))
    for xb in (235, 485):
        b.append(f'<line x1="{xb}" y1="30" x2="{xb}" y2="140" class="ac dash"/>' + T(xb, 160, t['customs_border'], 'tx xs c ac-t'))
        b.append(f'<line x1="{xb-33}" y1="85" x2="{xb+31}" y2="85" class="ln" marker-end="url(#fr-arr2)"/>')
    b.append(T(360, 184, t['customs_note'], 'tx xs c mt'))
    defs = '<defs><marker id="fr-arr2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--sx-hi)"/></marker></defs>'
    return svg(W, H, t['customs_label'], defs + ''.join(b), 'sx-art fr-half')


# ---------------------------------------------------------------- balance of the trip (hero)
def balance(t):
    W, H = 620, 420
    b = []
    px, py = 310, 70
    lx, ly, rx, ry = 115, 52, 505, 88
    b.append(f'<line x1="{px}" y1="{py}" x2="{px}" y2="372" class="ln"/><line x1="260" y1="372" x2="360" y2="372" class="ln thick"/>')
    b.append(f'<path d="M{px-14},{py+10} L{px},{py-8} L{px+14},{py+10} z" class="ln box"/>')
    b.append(f'<line x1="{lx}" y1="{ly}" x2="{rx}" y2="{ry}" class="ln thick"/>')
    bw, bh, gap = 210, 34, 7
    def stack(cx, top_y, items, cls, title, beam_y):
        out = [f'<line x1="{cx}" y1="{beam_y}" x2="{cx}" y2="{top_y}" class="ln"/>']
        y = top_y
        for it in items:
            out.append(f'<rect x="{cx-bw/2:.1f}" y="{y}" width="{bw}" height="{bh}" class="{cls}"/>' + T(cx, y + 22, it, 'tx sm c'))
            y += bh + gap
        out.append(f'<line x1="{cx-bw/2-10:.1f}" y1="{y+2}" x2="{cx+bw/2+10:.1f}" y2="{y+2}" class="ln thick"/>')
        out.append(T(cx, y + 30, title, 'tx up c' + (' ac-t' if 'ac' in cls else '')))
        return ''.join(out)
    n_c, n_g = len(t['bal_costs']), len(t['bal_gains'])
    b.append(stack(lx, 300 - n_c * (bh + gap), t['bal_costs'], 'ln box', t['bal_cost'], ly))
    b.append(stack(rx, 340 - n_g * (bh + gap), t['bal_gains'], 'ac soft', t['bal_gain'], ry))
    return svg(W, H, t['bal_label'], ''.join(b), 'sx-art fr-half')


# ---------------------------------------------------------------- mood along the trip (voice section)
def mood(t, moments):
    W, H = 1200, 400
    x0, x1, base, top = 50, 1150, 300, 46
    n = len(moments)
    X = lambda i: x0 + (x1 - x0) * i / (n - 1)
    Y = lambda v: base - (base - top) * v / 10
    b = [f'<line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" class="ln dim"/>',
         f'<line x1="{x0}" y1="{Y(5):.1f}" x2="{x1}" y2="{Y(5):.1f}" class="ln dim dash"/>',
         T(x0, 22, t['mood_axis'], 'tx up'), T(x1, 22, t['mood_hi'], 'tx xs r mt')]
    d = 'M' + ' '.join(f'{X(i):.1f},{Y(m[2]):.1f}' for i, m in enumerate(moments))
    b.append(f'<path d="{d}" class="ac thick" style="stroke-linejoin:round"/>')
    for i, m in enumerate(moments):
        b.append(f'<circle cx="{X(i):.1f}" cy="{Y(m[2]):.1f}" r="13" class="ln box" style="stroke:var(--vj-accent)"/>'
                 + T(X(i), Y(m[2]) + 5, str(i + 1), 'tx xs c ac-t'))
        for j, ln in enumerate(m[1].split('|')):
            b.append(T(X(i), base + 26 + j * 17, ln, 'tx xs c'))
    b.append(T(x0, H - 8, t['mood_note'], 'tx xs mt'))
    return svg(W, H, t['mood_label'], ''.join(b))
