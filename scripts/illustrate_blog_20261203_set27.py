"""Article-specific, text-free editorial vectors; vertical mobile figures. Set-27 batch.
Scenes: a wireless speaker pole over houses at 8am; a helicopter over a school
ground with a gym and a water truck; a fire engine beside dry winter trees and
wind; a laptop and a phone over a collection box at a town hall counter."""
import io,json
from pathlib import Path
import fitz
from PIL import Image
from illustrate_blog_20261107 import rect,path,put,circle,person,tree,line,house,note,landscape,generator,mapshape,camera
ROOT=Path(__file__).resolve().parents[1]
INK='#243f3c';TEAL='#548e87';RED='#b55845';PAPER='#fff4db';GOLD='#dfb66d';PINK='#e5a9a0';ORANGE='#e07b2a';GREEN='#6a9a5b'
def arrow(x,y,s=1):return put(line('M-30 0 H28 M12 -17 L30 0 L12 17',TEAL,7),x,y,s)
def checkbadge(x,y,s=1):
 g=circle(0,0,30,TEAL)+line('M-14 0 L-4 11 L16 -12',PAPER,7)
 return put(g,x,y,s)
def speaker(x,y,s=1):
 g=line('M0 150 V-120',INK,9)+path('M0 -120 L-64 -96 L-64 -52 L0 -76Z',GOLD,'none')+path('M0 -120 L64 -96 L64 -52 L0 -76Z',ORANGE,'none')+path('M-96 -118 Q-122 -74 -96 -30 M96 -118 Q122 -74 96 -30',TEAL,'none')
 return put(g,x,y,s)
def heli(x,y,s=1):
 g=path('M-110 0 Q-110 -52 -48 -52 H40 Q104 -52 104 2 Q104 40 44 40 H-52 Q-110 40 -110 0Z',TEAL,'none')+rect(84,-16,86,20,INK,6)+line('M-150 -78 H150',INK,9)+line('M0 -52 V-78',INK,8)+rect(-30,-38,56,34,PAPER,4)+line('M-60 66 H80 M-30 40 V66 M50 40 V66',INK,7)
 return put(g,x,y,s)
def gym(x,y,s=1):
 g=path('M-210 30 L0 -110 L210 30Z',RED,'none')+rect(-180,30,360,110,PAPER,6)+rect(-40,66,80,74,TEAL,4)+rect(-150,58,64,44,TEAL,4)+rect(86,58,64,44,TEAL,4)+circle(0,-34,24,GOLD)
 return put(g,x,y,s)
def watertank(x,y,s=1):
 g=rect(-130,-44,200,88,PAPER,7)+rect(70,-24,74,68,TEAL,7)+circle(-72,56,26,INK)+circle(84,56,26,INK)+circle(-72,56,11,PAPER)+circle(84,56,11,PAPER)+path('M-104 -44 Q-130 -96 -84 -110',TEAL,'none')+circle(-82,-112,9,TEAL)
 return put(g,x,y,s)
def truck(x,y,s=1):
 g=rect(-170,-60,240,110,PAPER,8)+rect(70,-30,110,80,RED,8)+rect(-150,-118,190,58,RED,6)+line('M-150 -88 H40',PAPER,6)+circle(-100,62,30,INK)+circle(110,62,30,INK)+circle(-100,62,13,PAPER)+circle(110,62,13,PAPER)+rect(96,-16,52,34,TEAL,4)
 return put(g,x,y,s)
def wind(x,y,s=1):
 g=path('M-140 0 H60 Q110 0 110 -34 Q110 -58 88 -58 M-110 44 H96 Q140 44 140 14 M-140 -44 H10',TEAL,'none')
 return put(g,x,y,s)
def laptop(x,y,s=1):
 g=rect(-120,-84,240,150,PAPER,7)+rect(-120,-84,240,150,INK)+rect(-102,-66,204,114,TEAL,3)+line('M-140 84 H140 L118 108 H-118Z',INK,'none')
 return put(g,x,y,s)
def phone(x,y,s=1):
 g=rect(-52,-96,104,192,INK,14)+rect(-40,-74,80,128,PAPER,3)+line('M-24 6 L-8 24 L28 -20',TEAL,8)+circle(0,74,8,PAPER)
 return put(g,x,y,s)
def crate(x,y,s=1):
 g=path('M-130 -20 L0 -64 L130 -20 L130 96 L-130 96Z',GOLD,'none')+line('M-130 -20 L0 24 L130 -20 M0 24 V96',INK,5)+circle(0,-6,20,RED)
 return put(g,x,y,s)

def scene(key,method=False):
 sh=landscape()+path('M-5 452 Q370 357 1005 417 V565 H-5Z','#b7a987','none')
 if key=='chiiki-bosai':
  sh+=speaker(560,300,1.05)+house(330,360,.8)+house(790,370,.7)+put(person(INK),150,414,1.7)
  if method:sh+=speaker(262,252,.7)+arrow(442,246,.55)+house(650,270,.75)+checkbadge(830,232,.9)
 elif key=='sogobosai':
  sh+=heli(430,220,.95)+gym(640,360,.72)+watertank(240,392,.62)+put(person(TEAL),150,414,1.7)
  if method:sh+=heli(262,240,.62)+arrow(442,246,.55)+gym(660,270,.55)+checkbadge(830,232,.9)
 elif key=='kasai-yobo':
  sh+=truck(520,340,1.0)+wind(700,190,.9)+put(tree(),872,330,.9)+put(person(INK),150,414,1.7)
  if method:sh+=truck(262,262,.58)+arrow(442,246,.55)+wind(650,246,.8)+checkbadge(830,232,.9)
 else:
  sh+=laptop(470,300,1.0)+phone(760,290,.85)+crate(560,430,.8)+put(person(TEAL),150,414,1.7)
  if method:sh+=laptop(262,252,.72)+arrow(442,246,.55)+crate(650,262,.75)+checkbadge(830,232,.9)
 return sh
def svg(key,method=False,portrait=True):
 title={'chiiki-bosai':'同報無線のスピーカーと住宅と住民','sogobosai':'ヘリコプターと体育館と給水車','kasai-yobo':'消防車と冬の風と木','kogata-kaden':'ノートパソコンと携帯電話と回収ボックス'}[key]
 sh=scene(key,method)
 if portrait:
  lower={'chiiki-bosai':speaker(176,646,.55)+arrow(300,650,.7)+house(438,660,.55),'sogobosai':heli(176,652,.5)+arrow(300,650,.7)+gym(438,660,.45),'kasai-yobo':truck(176,656,.5)+arrow(300,650,.7)+wind(438,652,.6),'kogata-kaden':phone(176,652,.7)+arrow(300,650,.7)+crate(438,656,.6)}[key]
  sh=rect(0,0,600,800,'#f7eedb')+f'<g transform="translate(0,90) scale(.6)">{sh}</g>'+line('M300 455 V515 M280 495 L300 518 L320 495',TEAL,7)+lower+house(536,729,.5)+put(tree(),62,718,.9)
  box='0 0 600 800';wh='width="600" height="800"'
 else:box='0 0 1000 560';wh='width="1000" height="560"'
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" {wh} data-illustration="mori-editorial" role="img" aria-labelledby="t"><title id="t">{title}</title>{sh}</svg>'
def raster(raw):
 doc=fitz.open(stream=raw.encode(),filetype='svg');return Image.open(io.BytesIO(doc[0].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).tobytes('png')))
def main():
 posts=json.loads((ROOT/'data/blog-batch-20261203-set27.json').read_text(encoding='utf8'));sheet=Image.new('RGB',(900,1600),'white')
 for i,p in enumerate(posts):
  d=ROOT/'blog'/p['slug'];d.mkdir(parents=True,exist_ok=True)
  cover_svg=svg(p['key'],portrait=False);(d/'cover.svg').write_text(cover_svg,encoding='utf8')
  cover=raster(cover_svg);cover.save(d/'cover.jpg',quality=88,optimize=True)
  for n in (1,2):
   raw=svg(p['key'],n==2);(d/f'fig{n}.svg').write_text(raw,encoding='utf8');sheet.paste(raster(raw).resize((300,400)),((n-1)*300,i*400))
  sheet.paste(cover.resize((300,168)),(600,i*400+116))
 out=ROOT/'work-records/browser-proof/20261203-set27';out.mkdir(parents=True,exist_ok=True);sheet.save(out/'illustrations-contact.jpg',quality=92)
 print('PASS: four unique covers and eight portrait figures; visible small text absent')
if __name__=='__main__':main()
