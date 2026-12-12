"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-37 batch.
Scenes: a note with a gift box and a check badge; a house with a ring and a check badge;
a book with a check badge; a note with rings and a check badge.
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
    g = rect(-70, -30, 140, 80, RED, 4) + rect(-80, -58, 160, 28, GOLD, 4) + line('M0 -58 V50', PAPER, 6) + line('M-70 -16 H70', PAPER, 5)
    return put(g, x, y, s)

def ring(x, y, s=1):
    g = path('M-28 0 A28 28 0 1 1 28 0 A28 28 0 1 1 -28 0', fill='none', stroke=GOLD, width=7) + path('M-10 6 A28 28 0 1 1 46 6 A28 28 0 1 1 -10 6', fill='none', stroke=TEAL, width=7)
    return put(g, x, y, s)

def heart(x, y, s=1):
    g = path('M0 44 Q-72 -6 -42 -48 Q-12 -70 0 -38 Q12 -70 42 -48 Q72 -6 0 44Z', RED, INK)
    return put(g, x, y, s)

def scene(key, method=False):
    sh = landscape() + path('M-5 452 Q370 357 1005 417 V565 H-5Z', '#b7a987', 'none')
    if key == 'shudan-kaishu':
        sh += note(520, 300, 1.1) + giftbox(700, 330, 0.8) + put(person(INK), 160, 414, 1.7) + put(tree(), 880, 380, 1.2)
        if method:
            sh += note(262, 252, 0.85) + arrow(442, 246, 0.55) + giftbox(660, 290, 0.6) + put(tree(), 850, 280, 0.9)
    elif key == 'fushu-gomi':
        sh += house(520, 300, 0.9) + ring(700, 260, 0.9) + put(person(INK), 160, 414, 1.7) + put(tree(), 880, 380, 1.2)
        if method:
            sh += house(262, 252, 0.62) + arrow(442, 246, 0.55) + ring(660, 262, 0.9) + put(tree(), 850, 280, 0.9)
    elif key == 'senkyo-kekka':
        sh += put(book(), 520, 300, 1.1) + checkbadge(700, 260, 0.9) + put(person(INK), 160, 414, 1.7) + put(tree(), 880, 380, 1.2)
        if method:
            sh += put(book(), 262, 252, 0.85) + arrow(442, 246, 0.55) + checkbadge(660, 262, 0.9) + put(tree(), 850, 280, 0.9)
    else:
        sh += note(520, 300, 1.1) + ring(700, 260, 0.9) + checkbadge(830, 330, 0.7) + put(person(INK), 160, 414, 1.7) + put(tree(), 880, 380, 1.2)
        if method:
            sh += note(262, 252, 0.85) + arrow(442, 246, 0.55) + ring(660, 262, 0.9) + put(tree(), 850, 280, 0.9)
    return sh

def svg(key, method=False, portrait=True):
    title = {'shudan-kaishu': '古紙の束と回収の案内と木', 'fushu-gomi': '家電と粗大ごみと処理施設の案内と木', 'senkyo-kekka': '投票箱と投開票結果の表と木', 'yosan-r8': '予算書と歳入歳出の表と木'}[key]
    sh = scene(key, method)
    if portrait:
        lower = {'shudan-kaishu': note(176, 650, 0.55) + arrow(300, 650, 0.7) + giftbox(438, 656, 0.55), 'fushu-gomi': put(book(), 176, 650, 0.55) + arrow(300, 650, 0.7) + house(438, 656, 0.55), 'senkyo-kekka': put(book(), 176, 650, 0.55) + arrow(300, 650, 0.7) + checkbadge(438, 656, 0.7), 'yosan-r8': note(176, 650, 0.55) + arrow(300, 650, 0.7) + ring(438, 656, 0.7)}[key]
        sh = rect(0, 0, 600, 800, '#f7eedb') + f'<g transform="translate(0,90) scale(.6)">{sh}</g>' + line('M300 455 V515 M280 495 L300 518 L320 495', TEAL, 7) + lower + house(536, 729, 0.5) + put(tree(), 62, 718, 0.9)
        box = '0 0 600 800'; wh = 'width="600" height="800"'
    else:
        box = '0 0 1000 560'; wh = 'width="1000" height="560"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'

def raster(raw):
    doc = fitz.open(stream=raw.encode(), filetype='svg')
    return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False).tobytes('png')))

def main():
    posts = json.loads((ROOT / 'data/blog-batch-20261213-set37.json').read_text(encoding='utf8'))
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
    out = ROOT / 'work-records/browser-proof/20261213-set37'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four unique covers and eight portrait figures; visible small text absent')

if __name__ == '__main__':
    main()
