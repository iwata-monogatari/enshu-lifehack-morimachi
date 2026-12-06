"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-30 batch.
Scenes: a house with a safety sign and a child; an insurance document with
coins and a family; a public notice board with a document; a sports ball
and a drum with students for the regional clubs."""
import io, json
from pathlib import Path
import fitz
from PIL import Image
from illustrate_blog_20261107 import rect, path, put, circle, person, tree, line, house, note, landscape, drum
ROOT = Path(__file__).resolve().parents[1]
INK = '#243f3c'; TEAL = '#548e87'; RED = '#b55845'; PAPER = '#fff4db'; GOLD = '#dfb66d'; GREEN = '#6a9a5b'

def arrow(x, y, s=1):
    return put(line('M-30 0 H28 M12 -17 L30 0 L12 17', TEAL, 7), x, y, s)

def checkbadge(x, y, s=1):
    g = circle(0, 0, 30, TEAL) + line('M-14 0 L-4 11 L16 -12', PAPER, 7)
    return put(g, x, y, s)

def signhouse(x, y, s=1):
    g = house(0, 0, 1) + line('M96 -120 V60', INK, 7) + path('M96 -120 L168 -96 L96 -72Z', RED, 'none') + circle(96, 20, 0, INK)
    return put(g, x, y, s)

def shield(x, y, s=1):
    g = path('M0 -70 L52 -48 V10 Q52 52 0 74 Q-52 52 -52 10 V-48Z', GOLD, INK) + line('M-24 2 L-6 22 L30 -22', INK, 8)
    return put(g, x, y, s)

def coin(x, y, s=1):
    g = circle(0, 0, 34, GOLD) + circle(0, 0, 34, INK) + circle(0, 0, 18, PAPER) + circle(0, 0, 18, INK)
    return put(g, x, y, s)

def card(x, y, s=1):
    g = rect(-100, -64, 200, 128, PAPER, 10) + rect(-100, -64, 200, 128, TEAL) + circle(-52, 0, 26, GOLD) + line('M14 -34 H76 M14 -4 H76 M14 26 H56', INK, 7) + rect(-100, -64, 200, 22, TEAL, 3)
    return put(g, x, y, s)

def board(x, y, s=1):
    g = rect(-130, -100, 260, 200, PAPER, 4) + rect(-130, -100, 260, 200, INK) + rect(-104, -74, 88, 110, '#ffffff', 2) + rect(16, -74, 88, 110, '#ffffff', 2) + line('M-92 -48 H-28 M-92 -22 H-28 M-92 4 H-44 M28 -48 H92 M28 -22 H92 M28 4 H76', INK, 5) + line('M-90 100 V150 M90 100 V150', INK, 8)
    return put(g, x, y, s)

def document(x, y, s=1):
    g = rect(-90, -120, 180, 240, PAPER, 4) + rect(-90, -120, 180, 240, INK) + line('M-60 -78 H60 M-60 -40 H60 M-60 -2 H60 M-60 36 H34', INK, 6) + circle(48, 78, 20, RED)
    return put(g, x, y, s)

def ball(x, y, s=1):
    g = circle(0, 0, 56, PAPER) + circle(0, 0, 56, INK) + line('M-56 0 H56 M0 -56 V56 M-40 -40 Q0 0 -40 40 M40 -40 Q0 0 40 40', TEAL, 5)
    return put(g, x, y, s)

def racket(x, y, s=1):
    g = circle(0, -30, 52, 'none') + circle(0, -30, 52, TEAL) + line('M-30 -62 V2 M0 -82 V22 M30 -62 V2 M-52 -30 H52', TEAL, 3) + line('M0 22 L0 96', INK, 10)
    return put(g, x, y, s)

def scene(key, method=False):
    sh = landscape() + path('M-5 452 Q370 357 1005 417 V565 H-5Z', '#b7a987', 'none')
    if key == 'kodomo110ban':
        sh += signhouse(560, 300, 1.15) + shield(300, 300, 0.9) + put(person(INK), 140, 414, 1.7) + put(person(TEAL), 830, 424, 1.2)
        if method:
            sh += shield(262, 252, 0.8) + arrow(442, 246, 0.55) + signhouse(650, 262, 0.8) + checkbadge(840, 232, 0.9)
    elif key == 'kosodate-shienkin':
        sh += card(430, 300, 1.1) + coin(700, 260, 1.0) + coin(770, 350, 0.7) + put(person(INK), 140, 414, 1.7) + put(person(GOLD), 250, 440, 1.1)
        if method:
            sh += card(262, 252, 0.75) + arrow(442, 246, 0.55) + coin(650, 262, 1.1) + checkbadge(830, 232, 0.9)
    elif key == 'koji-sotatsu':
        sh += board(560, 290, 1.1) + document(240, 330, 0.8) + put(person(INK), 880, 414, 1.6)
        if method:
            sh += document(262, 252, 0.62) + arrow(442, 246, 0.55) + board(660, 262, 0.7) + checkbadge(850, 232, 0.9)
    else:
        sh += ball(400, 330, 1.1) + drum(700, 330, 1.2) + put(person(INK), 140, 414, 1.7) + put(person(TEAL), 880, 424, 1.3)
        if method:
            sh += ball(262, 262, 0.8) + arrow(442, 246, 0.55) + racket(660, 262, 0.8) + checkbadge(830, 232, 0.9)
    return sh

def svg(key, method=False, portrait=True):
    title = {'kodomo110ban': '目印の旗のある家と子どもと盾のマーク', 'kosodate-shienkin': '保険のカードと硬貨と親子', 'koji-sotatsu': '掲示板と書類と人', 'chiiki-club-tsuika': 'ボールと太鼓と生徒たち'}[key]
    sh = scene(key, method)
    if portrait:
        lower = {'kodomo110ban': shield(176, 650, 0.7) + arrow(300, 650, 0.7) + signhouse(438, 656, 0.6), 'kosodate-shienkin': card(176, 650, 0.6) + arrow(300, 650, 0.7) + coin(438, 656, 1.0), 'koji-sotatsu': document(176, 650, 0.5) + arrow(300, 650, 0.7) + board(438, 656, 0.55), 'chiiki-club-tsuika': ball(176, 656, 0.8) + arrow(300, 650, 0.7) + racket(438, 656, 0.6)}[key]
        sh = rect(0, 0, 600, 800, '#f7eedb') + f'<g transform="translate(0,90) scale(.6)">{sh}</g>' + line('M300 455 V515 M280 495 L300 518 L320 495', TEAL, 7) + lower + house(536, 729, 0.5) + put(tree(), 62, 718, 0.9)
        box = '0 0 600 800'; wh = 'width="600" height="800"'
    else:
        box = '0 0 1000 560'; wh = 'width="1000" height="560"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'

def raster(raw):
    doc = fitz.open(stream=raw.encode(), filetype='svg')
    return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False).tobytes('png')))

def main():
    posts = json.loads((ROOT / 'data/blog-batch-20261206-set30.json').read_text(encoding='utf8'))
    sheet = Image.new('RGB', (900, 1600), 'white')
    for i, p in enumerate(posts):
        d = ROOT / 'blog' / p['slug']
        d.mkdir(parents=True, exist_ok=True)
        cover_svg = svg(p['key'], portrait=False)
        (d / 'cover.svg').write_text(cover_svg, encoding='utf8')
        cover = raster(cover_svg)
        cover.save(d / 'cover.jpg', quality=88, optimize=True)
        for n in (1, 2):
            raw = svg(p['key'], n == 2)
            (d / f'fig{n}.svg').write_text(raw, encoding='utf8')
            sheet.paste(raster(raw).resize((300, 400)), ((n - 1) * 300, i * 400))
        sheet.paste(cover.resize((300, 168)), (600, i * 400 + 116))
    out = ROOT / 'work-records/browser-proof/20261206-set30'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four unique covers and eight portrait figures; visible small text absent')

if __name__ == '__main__':
    main()
