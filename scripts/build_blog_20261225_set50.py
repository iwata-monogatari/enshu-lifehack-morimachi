"""Source capture and assembly for the December 25 set-50 batch (morimachi).
Adapted from build_blog_20261213_set37.py: same flow, cover.jpg -> cover.svg rewrite."""
import json,re,datetime,hashlib,concurrent.futures,urllib.request
from pathlib import Path
from bs4 import BeautifulSoup
from build_blog_20261104 import page,save
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'work-records/browser-proof/20261225-set50'
DATE='2026-12-25'
META=ROOT/'data/blog-batch-2026-12-25-set50.json'
POSTS=json.loads(META.read_text(encoding='utf8')) if META.exists() else []
SOURCES={
'bus-a':['袋井市「磐田線の運賃改定について（報告資料5）」','https://www.city.fukuroi.shizuoka.jp/material/files/group/8/houkoku5_R8-1.pdf'],
'bus-b':['森町「令和8年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa8nendotousyoyosangaiyou.pdf'],
'bus-c':['森町「森町公共交通利用券助成事業」','https://www.town.morimachi.shizuoka.jp/gyosei/kurashi_tetsuzuki/kokyokotsu/3390.html'],
'bus-d':['袋井市「磐田線運賃改定の提案資料」','https://www.city.fukuroi.shizuoka.jp/material/files/group/8/260209_2.pdf'],
'shinsui-a':['森町「令和8年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa8nendotousyoyosangaiyou.pdf'],
'shinsui-b':['森町「令和7年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa7nenndotousyoyosanngaiyou.pdf'],
'shinsui-c':['森町「令和8年3月森町議会定例会会議録（3月25日）」','https://www.town.morimachi.shizuoka.jp/material/files/group/13/R080325.pdf'],
'tameike-a':['森町「令和8年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa8nendotousyoyosangaiyou.pdf'],
'tameike-b':['森町「令和8年3月森町議会定例会会議録（3月25日）」','https://www.town.morimachi.shizuoka.jp/material/files/group/13/R080325.pdf'],
'tameike-c':['森町「水戸ヶ谷池ため池ハザードマップ」','https://www.town.morimachi.shizuoka.jp/material/files/group/30/7mitogaya.pdf'],
'kyushoku-a':['森町「令和8年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa8nendotousyoyosangaiyou.pdf'],
'kyushoku-b':['森町「令和7年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa7nenndotousyoyosanngaiyou.pdf'],
'kyushoku-c':['森町「令和8年3月森町議会定例会会議録（3月25日）」','https://www.town.morimachi.shizuoka.jp/material/files/group/13/R080325.pdf']}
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
  row.update(date=DATE,modified=DATE,axis='sun',home_description=p['description'],cta='official',primary_source='・'.join(SOURCES[k][0] for k in p['source_keys'])+'（2026年12月25日確認）',cover_alt=p['scene'],search_index=True)
  existing=next((r for r in data['posts'] if r['slug']==p['slug']),None)
  if existing:existing.update(row)
  else:data['posts'].append(row)
 save(ledger,data)
if __name__=='__main__':
 import sys
 if '--sources' in sys.argv:raise SystemExit(0 if fetch_sources() else 1)
 assemble()
