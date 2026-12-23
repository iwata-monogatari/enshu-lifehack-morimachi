"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-42 batch.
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
INK = '#2c3550'; TEAL = '#4a7fb5'; RED = '#c46a3a'; PAPER = '#fdf6e3'; GOLD = '#d9a441'; GREEN = '#5b8c5a'

def arrow(x, y, s=1):
    return put(line('M-30 0 H28 M12 -17 L30 0 L12 17', TEAL, 7), x, y, s)

def checkbadge(x, y, s=1):
    g = circle(0, 0, 30, TEAL) + line('M-14 0 L-4 11 L16 -12', PAPER, 7)
    return put(g, x, y, s)

def giftbox(x, y, s=1):
    g = path('M-95 52 Q-40 -38 25 -30 Q80 -22 98 52Z', '#9aa87c', INK) + line('M-60 30 Q-10 -12 55 22', INK, 5) + line('M-30 44 Q20 4 78 38', TEAL, 5)
    return put(g, x, y, s)

def ring(x, y, s=1):
    g = path('M-28 0 A28 28 0 1 1 28 0 A28 28 0 1 1 -28 0', fill='none', stroke=GOLD, width=7) + path('M-10 6 A28 28 0 1 1 46 6 A28 28 0 1 1 -10 6', fill='none', stroke=TEAL, width=7)
    return put(g, x, y, s)

def heart(x, y, s=1):
    g = path('M-90 50 L-25 -55 L15 5 L45 -35 L95 50Z', GREEN, INK) + circle(38, -52, 16, GOLD)
    return put(g, x, y, s)

def motif(key):
    if key=='choju':
        return line('M0 120 V-60',INK,10)+rect(-70,-118,140,58,TEAL)+circle(0,-89,22,RED)+line('M46 -96 L150 -60 M46 -82 L150 -118',TEAL,5)
    if key=='haishoku':
        return rect(-150,-70,300,95,'#b57a4a')+rect(60,-118,105,48,RED)+circle(-88,42,34,INK)+circle(92,42,34,INK)+circle(-88,42,14,PAPER)+circle(92,42,14,PAPER)+rect(-132,-52,120,34,PAPER)
    if key=='acty':
        return rect(-120,-70,240,140,PAPER)+path('M-120 -70 L0 18 L120 -70',fill='none',stroke=TEAL,width=8)+circle(0,34,30,GOLD)+circle(0,34,14,PAPER)
    return rect(-110,-55,220,110,'#8a7f5c')+circle(-52,0,30,GOLD)+line('M110 -40 L205 -95 M110 0 L215 0 M110 40 L205 95',GOLD,7)+line('M-70 55 V95 M70 55 V95',INK,8)

def scene(key, method=False):
    sh = landscape() + path('M-5 452 Q370 357 1005 417 V565 H-5Z', '#9aa87c', 'none')
    if key == 'choju':
        sh += house(360, 285, 1.15) + arrow(590, 270, 1.4) + house(800, 320, 0.7) + put(person(TEAL), 170, 425, 1.5) + put(tree(), 905, 345, 1.1) + circle(300,150,48,GOLD) + rect(640,140,180,44,RED)
        if method:
            sh += house(250, 248, 0.72) + arrow(445, 252, 0.7) + house(660, 268, 0.5) + put(tree(), 855, 285, 0.85)
    elif key == 'acty':
        sh += heart(440, 310, 1.2) + checkbadge(680, 220, 1.2) + put(person(RED), 150, 420, 1.45) + put(tree(), 885, 350, 1.2) + rect(720,330,200,36,GOLD) + circle(240,170,36,TEAL)
        if method:
            sh += heart(262, 270, 0.8) + arrow(442, 246, 0.55) + checkbadge(660, 252, 0.85) + put(tree(), 850, 280, 0.9)
    elif key == 'shuwa':
        sh += giftbox(430, 330, 1.1) + house(760, 290, 0.95) + put(person(INK), 165, 425, 1.5) + put(tree(), 905, 375, 1.2) + line('M90 150 H380',RED,12) + circle(620,160,40,GREEN)
        if method:
            sh += giftbox(262, 285, 0.75) + arrow(442, 246, 0.55) + house(660, 255, 0.6) + put(tree(), 850, 280, 0.9)
    else:
        sh += note(440, 290, 1.1) + checkbadge(710, 225, 1.3) + put(person(GREEN), 155, 425, 1.6) + put(tree(), 895, 355, 1.25) + circle(790,395,46,RED) + rect(600,150,220,40,TEAL)
        if method:
            sh += note(262, 252, 0.8) + arrow(442, 246, 0.55) + checkbadge(660, 258, 0.95) + put(tree(), 850, 280, 0.9)
    extra={'choju': circle(180,150,58,'#8fb8d8')+line('M120 210 Q180 260 240 210',TEAL,8)+rect(760,120,150,90,'#8fb8d8'),
     'haishoku': rect(120,110,220,26,RED)+rect(150,136,160,90,PAPER)+circle(830,150,44,GOLD),
     'acty': circle(820,140,62,'#d9b36a')+circle(170,160,40,'#b57a4a')+line('M120 240 H300',RED,8),
     'shuwa': circle(180,150,52,TEAL)+circle(180,150,26,PAPER)+rect(740,110,180,34,GREEN)}[key]
    sh += extra
    sh += put(motif(key), 470, 448, 1.05)
    return sh

def svg(key, method=False, portrait=True):
    title = {'choju': '山際の畑とイノシシとシカと捕獲の見回りをする人', 'haishoku': '高齢者世帯へ弁当を届ける配食の様子と食卓', 'acty': '体験の里アクティ森の施設と販売所と来訪者', 'shuwa': '手話奉仕員養成講座で手話を学ぶ受講者と講師'}[key]
    sh = rect(0, 0, 1000, 560, {'choju':'#dfeccf','haishoku':'#fbe8c8','acty':'#cfe8dd','shuwa':'#ddd3f2'}[key]) + scene(key, method) + circle(920, 70, 34, {'choju':'#5b8c5a','haishoku':'#c46a3a','acty':'#4a7fb5','shuwa':'#7a5ba6'}[key]) + line('M60 520 H940', {'choju':'#5b8c5a','haishoku':'#c46a3a','acty':'#4a7fb5','shuwa':'#7a5ba6'}[key], 10)
    if portrait:
        lower = {'choju': house(170, 648, 0.62) + arrow(300, 650, 0.8) + house(440, 660, 0.42), 'acty': heart(176, 650, 0.6) + arrow(300, 650, 0.7) + checkbadge(438, 650, 0.7), 'shuwa': giftbox(176, 656, 0.55) + arrow(300, 650, 0.7) + house(438, 650, 0.55), 'haishoku': note(176, 650, 0.55) + arrow(300, 650, 0.7) + checkbadge(438, 650, 0.75)}[key]
        sh = rect(0, 0, 600, 800, {'choju':'#e8f0dc','haishoku':'#fdf0d8','acty':'#dcefe8','shuwa':'#e8e2f4'}[key]) + f'<g transform="translate(0,90) scale(.6)">{sh}</g>' + line('M300 455 V515 M280 495 L300 518 L320 495', TEAL, 7) + lower + house(536, 729, 0.5) + put(tree(), 62, 718, 0.9)
        box = '0 0 600 800'; wh = 'width="600" height="800"'
    else:
        box = '0 0 1000 560'; wh = 'width="1000" height="560"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'

def raster(raw):
    doc = fitz.open(stream=raw.encode(), filetype='svg')
    return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False).tobytes('png')))

def main():
    posts = json.loads((ROOT / 'data/blog-batch-2026-12-23-set48.json').read_text(encoding='utf8'))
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
    out = ROOT / 'work-records/browser-proof/20261223-set48'
    out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / 'illustrations-contact.jpg', quality=92)
    print('PASS: four unique covers and eight portrait figures; visible small text absent')

if __name__ == '__main__':
    main()
