"""Source capture and assembly for the December 16 set-41 batch (morimachi).
Adapted from build_blog_20261213_set37.py: same flow, cover.jpg -> cover.svg rewrite."""
import json,re,datetime,hashlib,concurrent.futures,urllib.request
from pathlib import Path
from bs4 import BeautifulSoup
from build_blog_20261104 import page,save
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'work-records/browser-proof/20261216-set41'
DATE='2026-12-16'
META=ROOT/'data/blog-batch-2026-12-16-set41.json'
POSTS=json.loads(META.read_text(encoding='utf8')) if META.exists() else []
SOURCES={
'camera-a':['森町「令和8年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa8nendotousyoyosangaiyou.pdf'],
'camera-b':['森町「令和7年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa7nenndotousyoyosanngaiyou.pdf'],
'camera-c':['森町「令和6年3月森町議会定例会会議録」','https://www.town.morimachi.shizuoka.jp/material/files/group/13/R060325.pdf'],
'camera-d':['森町「令和5年6月森町議会定例会会議録」','https://www.town.morimachi.shizuoka.jp/material/files/group/13/kaigiroku050622.pdf'],
'jun-a':['森町「令和8年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa8nendotousyoyosangaiyou.pdf'],
'jun-b':['森町「令和7年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa7nenndotousyoyosanngaiyou.pdf'],
'jun-c':['森町「令和8年3月森町議会定例会会議録」','https://www.town.morimachi.shizuoka.jp/material/files/group/13/R080325.pdf'],
'jun-d':['森町「同報無線による町長からのお知らせ（令和2年度）」','https://www.town.morimachi.shizuoka.jp/gyosei/choseijoho/chochonoheya/4347.html'],
'mimai-a':['森町「令和8年3月森町議会定例会会議録」','https://www.town.morimachi.shizuoka.jp/material/files/group/13/R080325.pdf'],
'mimai-b':['森町「犯罪被害者等総合相談窓口を設置しました」','https://www.town.morimachi.shizuoka.jp/gyosei/bosai_anzen/bohan/1436.html'],
'jishu-a':['森町「同報無線による町長からのお知らせ（令和元年度）」','https://www.town.morimachi.shizuoka.jp/gyosei/choseijoho/chochonoheya/2500.html'],
'jishu-b':['森町「令和8年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa8nendotousyoyosangaiyou.pdf'],
'jishu-c':['森町「令和7年度一般会計当初予算案の概要」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/reiwa7nenndotousyoyosanngaiyou.pdf']}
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
  row.update(date=DATE,modified=DATE,axis='sat',home_description=p['description'],cta='official',primary_source='・'.join(SOURCES[k][0] for k in p['source_keys'])+'（2026年12月16日確認）',cover_alt=p['scene'],search_index=True)
  existing=next((r for r in data['posts'] if r['slug']==p['slug']),None)
  if existing:existing.update(row)
  else:data['posts'].append(row)
 save(ledger,data)
if __name__=='__main__':
 import sys
 if '--sources' in sys.argv:raise SystemExit(0 if fetch_sources() else 1)
 assemble()
