"""Source capture and assembly for the December 14 set-38 batch (morimachi).
Adapted from build_blog_20261213_set37.py: same flow, cover.jpg -> cover.svg rewrite."""
import json,re,datetime,hashlib,concurrent.futures,urllib.request
from pathlib import Path
from bs4 import BeautifulSoup
from build_blog_20261104 import page,save
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'work-records/browser-proof/20261214-set38'
DATE='2026-12-14'
META=ROOT/'data/blog-batch-20261214-set38.json'
POSTS=json.loads(META.read_text(encoding='utf8')) if META.exists() else []
SOURCES={
'shoukyaku-a':['森町「償却資産について」','https://www.town.morimachi.shizuoka.jp/gyosei/machinososhiki/zeimuka/shisanzeigakari/1/syoukyakusisan/537.html'],
'shoukyaku-b':['森町「太陽光発電設備に係る固定資産税(償却資産)の申告について」','https://www.town.morimachi.shizuoka.jp/gyosei/machinososhiki/zeimuka/shisanzeigakari/1/syoukyakusisan/1104.html'],
'shoukyaku-c':['森町「償却資産申告の手引（令和8年版）」','https://www.town.morimachi.shizuoka.jp/material/files/group/5/R8tebiki.pdf'],
'kigyoban-a':['森町「地方創生応援税制(企業版ふるさと納税)を活用した寄附を募集しています」','https://www.town.morimachi.shizuoka.jp/gyosei/kurashi_tetsuzuki/furusatonozei/1462.html'],
'kigyoban-b':['森町「ふるさと納税実績報告」','https://www.town.morimachi.shizuoka.jp/gyosei/kurashi_tetsuzuki/furusatonozei/2920.html'],
'kigyoban-c':['森町「第2期森町人口ビジョン及びまち・ひと・しごと創生総合戦略」','https://www.town.morimachi.shizuoka.jp/gyosei/choseijoho/machinokeikaku_torikumi/5604.html'],
'koukyou-a':['森町「森町公共施設等総合管理計画」','https://www.town.morimachi.shizuoka.jp/gyosei/choseijoho/machinokeikaku_torikumi/1335.html'],
'koukyou-b':['森町「森町公共施設等総合管理計画（令和4年3月改訂版）」','https://www.town.morimachi.shizuoka.jp/material/files/group/4/koukyoushisetsutousougoukanrikeikaku.pdf'],
'koukyou-c':['森町「森町公共施設個別施設計画」','https://www.town.morimachi.shizuoka.jp/gyosei/choseijoho/machinokeikaku_torikumi/2862.html'],
'ricchi-a':['森町「森町立地適正化計画に係る届出制度について」','https://www.town.morimachi.shizuoka.jp/gyosei/machinososhiki/kensetsuka/toshikeikakukakari/2/3268.html'],
'ricchi-b':['森町「森町立地適正化計画 届出の手引き」','https://www.town.morimachi.shizuoka.jp/material/files/group/9/tebiki20200611.pdf'],
'ricchi-c':['森町「森町立地適正化計画について」','https://www.town.morimachi.shizuoka.jp/gyosei/machinososhiki/kensetsuka/toshikeikakukakari/2/3345.html'],
'ricchi-d':['森町「森町立地適正化計画 第3章 立地適正化計画における区域設定」','https://www.town.morimachi.shizuoka.jp/material/files/group/9/r3sannsyou.pdf']}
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
  row.update(date=DATE,modified=DATE,axis='sat',home_description=p['description'],cta='official',primary_source='・'.join(SOURCES[k][0] for k in p['source_keys'])+'（2026年12月14日確認）',cover_alt=p['scene'],search_index=True)
  existing=next((r for r in data['posts'] if r['slug']==p['slug']),None)
  if existing:existing.update(row)
  else:data['posts'].append(row)
 save(ledger,data)
if __name__=='__main__':
 import sys
 if '--sources' in sys.argv:raise SystemExit(0 if fetch_sources() else 1)
 assemble()
