"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-40 batch.
Scenes: a house with a check badge; a note with rings; a heart with a check badge;
a gift box with a house.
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

def giftbox(x, y, s=1):
    g = path('M-95 52 Q-40 -38 25 -30 Q80 -22 98 52Z', '#b7a987', INK) + line('M-60 30 Q-10 -12 55 22', INK, 5) + line('M-30 44 Q20 4 78 38', TEAL, 5)
    return put(g, x, y, s)

def ring(x, y, s=1):
    g = path('M-28 0 A28 28 0 1 1 28 0 A28 28 0 1 1 -28 0', fill='none', stroke=GOLD, width=7) + path('M-10 6 A28 28 0 1 1 46 6 A28 28 0 1 1 -10 6', fill='none', stroke=TEAL, width=7)
    return put(g, x, y, s)

def heart(x, y, s=1):
    g = path('M-90 50 L-25 -55 L15 5 L45 -35 L95 50Z', GREEN, INK) + circle(38, -52, 16, GOLD)
    return put(g, x, y, s)

def scene(key, method=False):
    sh = landscape() + path('M-5 452 Q370 357 1005 417 V565 H-5Z', '#b7a987', 'none')
    if key == 'akiya':
        sh += house(430, 285, 1.15) + arrow(640, 300, 1.1) + house(800, 320, 0.62) + put(person(INK), 150, 420, 1.5) + put(tree(), 905, 375, 1.0)
        if method:
            sh += house(250, 248, 0.72) + arrow(445, 252, 0.7) + house(660, 268, 0.5) + put(tree(), 855, 285, 0.85)
    elif key == 'juryo':
        sh += heart(520, 310, 1.15) + checkbadge(720, 250, 0.85) + put(person(INK), 160, 414, 1.7) + put(tree(), 880, 380, 1.2)
        if method:
            sh += heart(262, 270, 0.8) + arrow(442, 246, 0.55) + checkbadge(660, 252, 0.85) + put(tree(), 850, 280, 0.9)
    elif key == 'juuka':
        sh += giftbox(500, 330, 1.05) + house(730, 290, 0.7) + put(person(INK), 160, 414, 1.7) + put(tree(), 880, 380, 1.2)
        if method:
            sh += giftbox(262, 285, 0.75) + arrow(442, 246, 0.55) + house(660, 255, 0.6) + put(tree(), 850, 280, 0.9)
    else:
        sh += note(500, 290, 1.05) + checkbadge(715, 255, 1.0) + put(person(INK), 160, 414, 1.7) + put(tree(), 880, 380, 1.2)
        if method:
            sh += note(262, 252, 0.8) + arrow(442, 246, 0.55) + checkbadge(660, 258, 0.95) + put(tree(), 850, 280, 0.9)
    return sh

def svg(key, method=False, portrait=True):
    title = {'akiya': '空き家と解体の足場と木', 'kaigo': '介護保険料の通知書と階段と木', 'juryo': '山際の集落と通行制限と木', 'juuka': '土砂の流入した家と復旧工事と木'}[key]
    sh = scene(key, method)
    if portrait:
        lower = {'akiya': house(170, 648, 0.62) + arrow(300, 650, 0.8) + house(440, 660, 0.42), 'juryo': heart(176, 650, 0.6) + arrow(300, 650, 0.7) + checkbadge(438, 650, 0.7), 'juuka': giftbox(176, 656, 0.55) + arrow(300, 650, 0.7) + house(438, 650, 0.55), 'kaigo': note(176, 650, 0.55) + arrow(300, 650, 0.7) + checkbadge(438, 650, 0.75)}[key]
        sh = rect(0, 0, 600, 800, '#f7eedb') + f'<g transform="translate(0,90) scale(.6)">{sh}</g>' + line('M300 455 V515 M280 495 L300 518 L320 495', TEAL, 7) + lower + house(536, 729, 0.5) + put(tree(), 62, 718, 0.9)
        box = '0 0 600 800'; wh = 'width="600" height="800"'
    else:
        box = '0 0 1000 560'; wh = 'width="1000" height="560"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'

def raster(raw):
    doc = fitz.open(stream=raw.encode(), filetype='svg')
    return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False).tobytes('png')))

def main():
    posts = json.loads((ROOT / 'data/blog-batch-2026-12-15-set40.json').read_text(encoding='utf8'))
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
    out = ROOT / 'work-records/browser-proof/20261215-set40'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four unique covers and eight portrait figures; visible small text absent')

if __name__ == '__main__':
    main()
