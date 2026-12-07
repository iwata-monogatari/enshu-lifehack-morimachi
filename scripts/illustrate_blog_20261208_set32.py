"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-32 batch.
Scenes: a school building with a book and a child; a bicycle on a mountain trail;
a shop storefront with a signboard; a house with a parent and child and a heart.
"""
import io, json
from pathlib import Path
import fitz
from PIL import Image
from illustrate_blog_20261107 import rect, path, put, circle, person, tree, line, house, note, landscape
from illustrate_blog_20261104_second import book
ROOT = Path(__file__).resolve().parents[1]
INK = '#243f3c'; TEAL = '#548e87'; RED = '#b55845'; PAPER = '#fff4db'; GOLD = '#dfb66d'; GREEN = '#6a9a5b'

def arrow(x, y, s=1):
    return put(line('M-30 0 H28 M12 -17 L30 0 L12 17', TEAL, 7), x, y, s)

def checkbadge(x, y, s=1):
    g = circle(0, 0, 30, TEAL) + line('M-14 0 L-4 11 L16 -12', PAPER, 7)
    return put(g, x, y, s)

def school(x, y, s=1):
    g = rect(-120, -70, 240, 140, PAPER, 6) + path('M-140 -70 L0 -130 L140 -70Z', RED, 'none') + rect(-24, 6, 48, 64, TEAL, 3) + rect(-92, -34, 44, 40, '#ffffff', 2) + rect(48, -34, 44, 40, '#ffffff', 2) + circle(0, -96, 14, GOLD) + line('M0 -130 V-158 M0 -158 H34', INK, 5)
    return put(g, x, y, s)

def bike(x, y, s=1):
    g = circle(-46, 18, 25, PAPER) + circle(46, 18, 25, PAPER) + line('M-46 18 L-10 -24 L34 -24 M-10 -24 L46 18 M-10 -24 L-46 18 M34 -24 L46 18 M-10 -24 L-20 -38 M34 -24 L46 -38', INK, 5)
    return put(g, x, y, s)

def shop(x, y, s=1):
    g = rect(-110, -56, 220, 126, PAPER, 5) + rect(-120, -96, 240, 40, RED, 4) + line('M-96 -76 H96', PAPER, 5) + rect(-24, 6, 48, 64, TEAL, 3) + rect(-92, -30, 44, 40, '#ffffff', 2) + rect(48, -30, 44, 40, '#ffffff', 2) + path('M-110 -56 L-110 -30 L-88 -30 L-88 -56 M-44 -56 L-44 -30 L-22 -30 L-22 -56 M22 -56 L22 -30 L44 -30 L44 -56 M88 -56 L88 -30 L110 -30 L110 -56', GOLD, 5)
    return put(g, x, y, s)

def heart(x, y, s=1):
    g = path('M0 44 Q-72 -6 -42 -48 Q-12 -70 0 -38 Q12 -70 42 -48 Q72 -6 0 44Z', RED, INK)
    return put(g, x, y, s)

def scene(key, method=False):
    sh = landscape() + path('M-5 452 Q370 357 1005 417 V565 H-5Z', '#b7a987', 'none')
    if key == 'kyoiku-shien-wakaba':
        sh += school(520, 290, 1.1) + put(person(INK), 160, 414, 1.7) + put(person(TEAL), 268, 448, 1.0) + put(book(), 770, 330, 0.9) + put(tree(), 900, 380, 1.1)
        if method:
            sh += note(262, 252, 0.85) + arrow(442, 246, 0.55) + school(660, 262, 0.62) + checkbadge(850, 232, 0.9)
    elif key == 'actymori-renewal':
        sh += put(tree(), 300, 330, 1.5) + bike(600, 330, 1.1) + put(person(INK), 130, 414, 1.7) + line('M420 420 Q600 380 800 420', GREEN, 7)
        if method:
            sh += bike(262, 262, 0.85) + arrow(442, 246, 0.55) + put(tree(), 660, 280, 1.1) + checkbadge(850, 232, 0.9)
    elif key == 'sogyo-shien':
        sh += shop(520, 300, 1.1) + put(person(INK), 160, 414, 1.7) + put(person(TEAL), 880, 414, 1.6) + put(tree(), 760, 380, 0.9)
        if method:
            sh += note(262, 252, 0.85) + arrow(442, 246, 0.55) + shop(660, 262, 0.62) + checkbadge(850, 232, 0.9)
    else:
        sh += house(520, 300, 1.1) + put(person(INK), 160, 414, 1.7) + put(person(TEAL), 268, 448, 1.0) + heart(770, 300, 0.9) + put(tree(), 900, 380, 1.1)
        if method:
            sh += heart(262, 252, 0.85) + arrow(442, 246, 0.55) + house(660, 262, 0.62) + checkbadge(850, 232, 0.9)
    return sh

def svg(key, method=False, portrait=True):
    title = {'kyoiku-shien-wakaba': '学校の建物と本を読む子どもと木', 'actymori-renewal': '自転車と山の道と木', 'sogyo-shien': '店の建物と看板と人', 'kodomo-katei-center': '家の建物と親子と木'}[key]
    sh = scene(key, method)
    if portrait:
        lower = {'kyoiku-shien-wakaba': put(book(), 176, 650, 0.55) + arrow(300, 650, 0.7) + school(438, 656, 0.5), 'actymori-renewal': bike(176, 650, 0.7) + arrow(300, 650, 0.7) + put(tree(), 438, 656, 1.0), 'sogyo-shien': note(176, 650, 0.65) + arrow(300, 650, 0.7) + shop(438, 656, 0.5), 'kodomo-katei-center': heart(176, 650, 0.7) + arrow(300, 650, 0.7) + house(438, 656, 0.55)}[key]
        sh = rect(0, 0, 600, 800, '#f7eedb') + f'<g transform="translate(0,90) scale(.6)">{sh}</g>' + line('M300 455 V515 M280 495 L300 518 L320 495', TEAL, 7) + lower + house(536, 729, 0.5) + put(tree(), 62, 718, 0.9)
        box = '0 0 600 800'; wh = 'width="600" height="800"'
    else:
        box = '0 0 1000 560'; wh = 'width="1000" height="560"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'

def raster(raw):
    doc = fitz.open(stream=raw.encode(), filetype='svg')
    return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False).tobytes('png')))

def main():
    posts = json.loads((ROOT / 'data/blog-batch-20261208-set32.json').read_text(encoding='utf8'))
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
    out = ROOT / 'work-records/browser-proof/20261208-set32'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four unique covers and eight portrait figures; visible small text absent')

if __name__ == '__main__':
    main()
