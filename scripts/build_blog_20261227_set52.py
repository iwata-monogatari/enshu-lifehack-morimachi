"""Source capture and assembly for the December 27 set-52 batch (morimachi).
Adapted from build_blog_20261213_set37.py: same flow, cover.jpg -> cover.svg rewrite."""
import json,re,datetime,hashlib,concurrent.futures,urllib.request
from pathlib import Path
from bs4 import BeautifulSoup
from build_blog_20261104 import page,save
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'work-records/browser-proof/20261227-set52'
DATE='2026-12-27'
META=ROOT/'data/blog-batch-2026-12-27-set52.json'
POSTS=json.loads(META.read_text(encoding='utf8')) if META.exists() else []
SOURCES={
'kouki-a':['森町「令和8年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa8nendotousyoyosangaiyou.pdf'],
'kouki-b':['森町「令和8年3月森町議会定例会会議録（3月25日）」','https://www.town.morimachi.shizuoka.jp/material/files/group/13/R080325.pdf'],
'kouki-c':['静岡県後期高齢者医療広域連合「令和8年度（令和7年度実績）静岡県後期高齢者医療の概況」','https://www.shizuoka-ki.jp/wp-shizuoka-ki/wp-content/themes/shizuoka-ki/shared/file/information/disclosure/overview/%E4%BB%A4%E5%92%8C8%E5%B9%B4%E5%BA%A6%EF%BC%88%E4%BB%A4%E5%92%8C7%E5%B9%B4%E5%BA%A6%E5%AE%9F%E7%B8%BE%EF%BC%89.pdf'],
'kouki-d':['厚生労働省「後期高齢者医療制度の令和8・9年度の保険料率について」','https://www.mhlw.go.jp/stf/newpage_72371.html'],
'kouki-e':['静岡県「後期高齢者医療制度の徴収に関するお問い合わせ先」','https://www.pref.shizuoka.jp/kenkofukushi/iryo/kenkohoken/1024895.html'],
'hoiku-a':['森町「令和8年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa8nendotousyoyosangaiyou.pdf'],
'hoiku-b':['森町「広報もりまち令和6年8月号（保育園・幼稚園入所申込みのご案内）」','https://www.town.morimachi.shizuoka.jp/material/files/group/29/kouho_202408-2.pdf'],
'hoiku-c':['森町「令和6年3月のお知らせ（町長の部屋）」','https://www.town.morimachi.shizuoka.jp/gyosei/choseijoho/chochonoheya/4890.html'],
'hoiku-d':['日テレNEWS NNN「第2子以降の2歳児保育料 来年度から年収470万円未満など一部世帯の無償化で合意」（2026年12月23日掲載）','https://news.ntv.co.jp/category/society/37b79b8ec246488ebdaedd8c7e65cd8b'],
'hoiku-e':['産経ニュース「第2子以降の2歳児保育料無償化へ 来年9月から」（2026年12月23日掲載）','https://www.sankei.com/article/20261223-NWVX45UNURNUFHMCUTJE4GWOTE/'],
'shobo-a':['森町「令和8年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa8nendotousyoyosangaiyou.pdf'],
'shobo-b':['森町「令和8年3月森町議会定例会会議録（3月9日）」','https://www.town.morimachi.shizuoka.jp/material/files/group/13/R080309.pdf'],
'shobo-c':['森町「森町地域防災計画（令和7年度修正）」','https://www.town.morimachi.shizuoka.jp/material/files/group/3/morimachichiikibousaiiltupabnn.pdf'],
'shobo-d':['袋井市森町広域行政組合「令和7年度決算審査意見書」（袋井市公式掲載）','https://www.city.fukuroi.shizuoka.jp/material/files/group/89/HP2026gyoseikumiai.pdf'],
'kuruma-a':['森町「令和8年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa8nendotousyoyosangaiyou.pdf'],
'kuruma-b':['森町「平成27年5月森町議会臨時会会議録」','https://www.town.morimachi.shizuoka.jp/material/files/group/13/k270511.pdf'],
'kuruma-c':['森町「広報もりまち平成28年3月号」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/201603_kouho_morimachi.pdf'],
'kuruma-d':['静岡県「静岡県公報号外第31号（令和8年3月31日）」','https://www.pref.shizuoka.jp/_res/projects/default_project/_page_/001/078/951/080331-g31.pdf'],
'kuruma-e':['総務省「2019年10月1日、自動車の税が大きく変わります」','https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/131410.html']}
def fetch_sources():
 OUT.mkdir(parents=True,exist_ok=True)
 def fetch(k):
  url=SOURCES[k][1]
  try:
   op=urllib.request.build_opener()
   with op.open(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as r:data=r.read();status=r.status;final=r.url
   (OUT/f'source-{k}.bin').write_bytes(data)
   if data[:5]==b'%PDF-':
    import fitz as _fitz
    _doc=_fitz.open(stream=data,filetype='pdf')
    (OUT/f'source-{k}.txt').write_text('\n'.join(_pg.get_text() for _pg in _doc),encoding='utf8')
   elif data[:2]==b'PK':
    import io,zipfile
    z=zipfile.ZipFile(io.BytesIO(data));xml=z.read('word/document.xml').decode('utf8')
    txt=re.sub(r'</w:p>','\n',xml);txt=re.sub(r'<[^>]+>','',txt)
    (OUT/f'source-{k}.txt').write_text(txt,encoding='utf8')
   else:
    s=BeautifulSoup(data,'html.parser')
    for e in s.select('script,style'):e.decompose()
    (OUT/f'source-{k}.txt').write_text(s.get_text(' ',strip=True),encoding='utf8')
   return dict(key=k,url=url,status=status,final_url=final,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data),checked_at=datetime.datetime.now().isoformat())
  except Exception as e:return dict(key=k,url=url,status=0,error=str(e))
 with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:rows=list(ex.map(fetch,SOURCES))
 save(OUT/'sources-http.json',rows)
 print(json.dumps([dict(key=r['key'],status=r['status'],error=r.get('error','')) for r in rows],ensure_ascii=False))
 return all(r['status']==200 for r in rows)

def assemble():
 ledger=ROOT/'data/blog-posts.json';data=json.loads(ledger.read_text(encoding='utf8'))
 for p in POSTS:
  folder=ROOT/'blog'/p['slug'];folder.mkdir(exist_ok=True)
  p['sources']=p['source_keys'];page(p,folder,SOURCES,date=DATE)
  f=folder/'index.html';raw=f.read_text(encoding='utf8')
  raw=re.sub(r'(src="/blog/[^\"]+/fig[12]\.svg") width="1000" height="560"',r'\1 width="600" height="800"',raw)
  raw=raw.replace('公開状況や案内は変わる場合があります。現地を訪れる前に管理者の最新案内をご確認ください。','サービスや手続きの案内は変わる場合があります。利用・申請前に公式の最新案内をご確認ください。')
  raw=raw.replace('/blog/'+p['slug']+'/cover.jpg','/blog/'+p['slug']+'/cover.svg')
  f.write_text(raw,encoding='utf8')
  rev=ROOT/'blog'/p['reverse']/'index.html';old=rev.read_text(encoding='utf8');href='/blog/'+p['slug']+'/'
  if href not in old:
   start=old.index('<div class="post-editorial-body">');paras=list(re.finditer(r'<p(?:\s[^>]*)?>.*?</p>',old[start:],re.S));pos=start+paras[4].end()
   old=old[:pos]+f'<p>{p["lead"]}<a href="{href}">{p["title"]}</a>で確認できます。</p>'+old[pos:]
   old=re.sub(r'("dateModified"\s*:\s*")[^\"]+',r'\g<1>'+DATE,old)
   old=old.replace('/assets/blog.css','/assets/site.css')
   rev.write_text(old,encoding='utf8')
  next(r for r in data['posts'] if r['slug']==p['reverse'])['modified']=DATE
  row={k:p[k] for k in ['slug','title','query','description']}
  row.update(date=DATE,modified=DATE,axis='sun',home_description=p['description'],cta='official',primary_source='・'.join(SOURCES[k][0] for k in p['source_keys'])+'（2026年12月27日確認）',cover_alt=p['scene'],search_index=True)
  existing=next((r for r in data['posts'] if r['slug']==p['slug']),None)
  if existing:existing.update(row)
  else:data['posts'].append(row)
 save(ledger,data)
if __name__=='__main__':
 import sys
 if '--sources' in sys.argv:raise SystemExit(0 if fetch_sources() else 1)
 assemble()
