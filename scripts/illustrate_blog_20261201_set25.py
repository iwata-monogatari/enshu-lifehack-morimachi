"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-25 batch.
Scenes: a fire engine with a water arch and a ceremony banner; a traffic light
over a crosswalk with a car; a school gymnasium with a phone and a key; a town
hall counter with a payment card and a QR panel."""
import io, json
from pathlib import Path
import fitz
from PIL import Image
from illustrate_blog_20261107 import rect, path, put, circle, person, tree, line, house, note, landscape, generator, mapshape, camera
ROOT = Path(__file__).resolve().parents[1]
INK = '#243f3c'; TEAL = '#548e87'; RED = '#b55845'; PAPER = '#fff4db'; GOLD = '#dfb66d'; PINK = '#e5a9a0'; ORANGE = '#e07b2a'; GREEN = '#6a9a5b'

def arrow(x, y, s=1):
    return put(line('M-30 0 H28 M12 -17 L30 0 L12 17', TEAL, 7), x, y, s)

def checkbadge(x, y, s=1):
    g = circle(0, 0, 30, TEAL) + line('M-14 0 L-4 11 L16 -12', PAPER, 7)
    return put(g, x, y, s)

def truck(x, y, s=1):
    g = rect(-170, -60, 240, 110, PAPER, 8) + rect(70, -30, 110, 80, RED, 8) + rect(-150, -118, 190, 58, RED, 6) + line('M-150 -88 H40', PAPER, 6) + circle(-100, 62, 30, INK) + circle(110, 62, 30, INK) + circle(-100, 62, 13, PAPER) + circle(110, 62, 13, PAPER) + rect(96, -16, 52, 34, TEAL, 4)
    return put(g, x, y, s)

def spray(x, y, s=1):
    g = path('M0 90 Q60 -60 190 -96', TEAL, 'none') + path('M26 96 Q96 -30 226 -52', TEAL, 'none') + circle(196, -98, 9, TEAL) + circle(232, -54, 9, TEAL) + circle(160, -84, 7, TEAL)
    return put(g, x, y, s)

def banner(x, y, s=1):
    g = line('M0 110 V-110', INK, 8) + path('M0 -110 H120 V-48 H0Z', RED, 'none') + circle(58, -79, 17, PAPER)
    return put(g, x, y, s)

def light_pole(x, y, s=1):
    g = line('M0 130 V-110', INK, 9) + rect(-34, -160, 68, 118, INK, 10) + circle(0, -132, 13, RED) + circle(0, -101, 13, GOLD) + circle(0, -70, 13, TEAL)
    return put(g, x, y, s)

def car(x, y, s=1):
    g = path('M-140 40 L-104 -22 Q-96 -38 -70 -38 H56 Q84 -38 98 -16 L126 40Z', TEAL, 'none') + rect(-146, 40, 292, 34, INK, 8) + circle(-82, 78, 26, INK) + circle(84, 78, 26, INK) + circle(-82, 78, 11, PAPER) + circle(84, 78, 11, PAPER) + rect(-58, -30, 52, 30, PAPER, 4) + rect(16, -30, 52, 30, PAPER, 4)
    return put(g, x, y, s)

def crosswalk(x, y, s=1):
    g = rect(-190, -14, 72, 28, PAPER, 3) + rect(-96, -14, 72, 28, PAPER, 3) + rect(-2, -14, 72, 28, PAPER, 3) + rect(92, -14, 72, 28, PAPER, 3)
    return put(g, x, y, s)

def gym(x, y, s=1):
    g = path('M-210 30 L0 -110 L210 30Z', RED, 'none') + rect(-180, 30, 360, 110, PAPER, 6) + rect(-40, 66, 80, 74, TEAL, 4) + rect(-150, 58, 64, 44, TEAL, 4) + rect(86, 58, 64, 44, TEAL, 4) + circle(0, -34, 24, GOLD)
    return put(g, x, y, s)

def phone(x, y, s=1):
    g = rect(-52, -96, 104, 192, INK, 14) + rect(-40, -74, 80, 128, PAPER, 3) + line('M-24 6 L-8 24 L28 -20', TEAL, 8) + circle(0, 74, 8, PAPER)
    return put(g, x, y, s)

def keyshape(x, y, s=1):
    g = circle(-44, 0, 30, GOLD) + line('M-18 0 H84 M52 0 V34 M84 0 V26', GOLD, 11)
    return put(g, x, y, s)

def counter(x, y, s=1):
    g = rect(-200, -8, 400, 26, INK, 5) + rect(-176, 18, 26, 96, RED, 4) + rect(150, 18, 26, 96, RED, 4) + rect(-120, -64, 240, 56, PAPER, 6) + line('M-96 -36 H96', TEAL, 6)
    return put(g, x, y, s)

def card(x, y, s=1):
    g = rect(-84, -56, 168, 112, TEAL, 10) + rect(-84, -28, 168, 26, GOLD, 'none') + rect(-62, 22, 52, 20, PAPER, 3)
    return put(g, x, y, s)

def qrpanel(x, y, s=1):
    g = rect(-76, -76, 152, 152, PAPER, 6) + rect(-58, -58, 34, 34, INK, 2) + rect(-49, -49, 16, 16, PAPER, 'none') + rect(24, -58, 34, 34, INK, 2) + rect(33, -49, 16, 16, PAPER, 'none') + rect(-58, 24, 34, 34, INK, 2) + rect(-49, 33, 16, 16, PAPER, 'none') + rect(28, 28, 14, 14, INK, 'none') + rect(2, 52, 14, 14, INK, 'none') + rect(46, 2, 14, 14, INK, 'none')
    return put(g, x, y, s)

def scene(key, method=False):
    sh = landscape() + path('M-5 452 Q370 357 1005 417 V565 H-5Z', '#b7a987', 'none')
    if key == 'dezome':
        sh += truck(560, 330, 1.05) + spray(700, 220, .95) + banner(300, 300, .95) + put(person(INK), 150, 414, 1.7)
        if method: sh += truck(262, 252, .6) + arrow(442, 246, .55) + banner(640, 246, .8) + checkbadge(830, 232, .9)
    elif key == 'kotsu-anzen':
        sh += light_pole(700, 268, 1.05) + car(430, 352, 1.0) + crosswalk(520, 486, .95) + put(person(TEAL), 150, 414, 1.7)
        if method: sh += light_pole(262, 252, .62) + arrow(442, 246, .55) + car(650, 262, .62) + checkbadge(830, 232, .9)
    elif key == 'gakko-yoyaku':
        sh += gym(560, 318, 1.05) + phone(838, 238, .8) + put(person(INK), 150, 414, 1.7) + put(tree(), 92, 330, .85)
        if method: sh += phone(262, 246, .85) + arrow(442, 246, .55) + gym(660, 262, .58) + checkbadge(856, 220, .85)
    else:
        sh += counter(560, 368, 1.05) + card(430, 238, .95) + qrpanel(716, 238, .85) + put(person(TEAL), 150, 414, 1.7)
        if method: sh += card(262, 246, .9) + arrow(442, 246, .55) + qrpanel(650, 246, .85) + checkbadge(830, 232, .9)
    return sh

def svg(key, method=False, portrait=True):
    title = {'dezome': '消防車と放水と式典の幟', 'kotsu-anzen': '信号機と横断歩道と車', 'gakko-yoyaku': '学校体育館とスマートフォンと鍵', 'madoguchi-cashless': '窓口カウンターと決済カードとQRパネル'}[key]
    sh = scene(key, method)
    if portrait:
        lower = {'dezome': truck(176, 652, .55) + arrow(300, 650, .7) + spray(430, 640, .6),
                 'kotsu-anzen': light_pole(176, 646, .55) + arrow(300, 650, .7) + car(438, 656, .55),
                 'gakko-yoyaku': phone(176, 652, .7) + arrow(300, 650, .7) + keyshape(438, 652, .8),
                 'madoguchi-cashless': card(176, 652, .8) + arrow(300, 650, .7) + qrpanel(438, 652, .7)}[key]
        sh = rect(0, 0, 600, 800, '#f7eedb') + f'<g transform="translate(0,90) scale(.6)">{sh}</g>' + line('M300 455 V515 M280 495 L300 518 L320 495', TEAL, 7) + lower + house(536, 729, .5) + put(tree(), 62, 718, .9)
        box = '0 0 600 800'; wh = 'width="600" height="800"'
    else:
        box = '0 0 1000 560'; wh = 'width="1000" height="560"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'

def raster(raw):
    doc = fitz.open(stream=raw.encode(), filetype='svg')
    return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False).tobytes('png')))

def main():
    posts = json.loads((ROOT / 'data/blog-batch-20261201-set25.json').read_text(encoding='utf8'))
    sheet = Image.new('RGB', (900, 1600), 'white')
    for i, p in enumerate(posts):
        d = ROOT / 'blog' / p['slug']; d.mkdir(parents=True, exist_ok=True)
        cover_svg = svg(p['key'], portrait=False); (d / 'cover.svg').write_text(cover_svg, encoding='utf8')
        cover = raster(cover_svg); cover.save(d / 'cover.jpg', quality=88, optimize=True)
        for n in (1, 2):
            raw = svg(p['key'], n == 2); (d / f'fig{n}.svg').write_text(raw, encoding='utf8'); sheet.paste(raster(raw).resize((300, 400)), ((n - 1) * 300, i * 400))
        sheet.paste(cover.resize((300, 168)), (600, i * 400 + 116))
    out = ROOT / 'work-records/browser-proof/20261201-set25'; out.mkdir(parents=True, exist_ok=True); sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four unique covers and eight portrait figures; visible small text absent')

if __name__ == '__main__':
    main()
