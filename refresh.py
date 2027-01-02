"""Run with Python 3.11+ in the site directory. No tokens required."""
import csv,json,re,datetime as dt,urllib.request,urllib.parse
from pathlib import Path
from zoneinfo import ZoneInfo
today=dt.datetime.now(ZoneInfo('Asia/Taipei')).date()
cities='基隆市 臺北市 新北市 桃園市 新竹市 新竹縣 苗栗縣 臺中市 彰化縣 南投縣 雲林縣 嘉義市 嘉義縣 臺南市 高雄市 屏東縣 宜蘭縣 花蓮縣 臺東縣 澎湖縣 金門縣 連江縣'.split()
def collect():
 rows=list(csv.reader(open('manual.tsv',encoding='utf8'),delimiter='\t'))
 for c in [6,17]:
  url=f'https://cloud.culture.tw/frontsite/trans/SearchShowAction.do?category={c}&method=doFindTypeJ'
  with urllib.request.urlopen(url,timeout=45) as response:
   data=json.loads(response.read().decode('utf-8-sig'))
  if not isinstance(data,list) or not data:raise ValueError('Empty feed '+str(c))
  print(c,len(data))
  for e in data:
   title=e['title'].strip()
   if re.search('取消|延期|無限卡|周邊館|Upgrade|已停辦',title,re.I):continue
   cat=next((x for x in ['同人展','音樂祭','演唱會','大型節慶','運動賽事'] if x in title),'主題展覽' if c==6 else '')
   if not cat or (c==17 and '2026' in title):continue
   link=(e.get('sourceWebPromote') or e.get('webSales') or '').strip()
   if not link.startswith('https://') or urllib.parse.urlsplit(link).hostname in ['lihi1.me','reurl.cc','bit.ly']:continue
   for x in e['showInfo']:
    addr=(x.get('location') or '').replace('台','臺')
    venue=(x.get('locationName') or '').strip()
    city=next((v for v in cities if v in addr or v in venue.replace('台','臺')),None)
    if not city or not venue or '=' in venue:continue
    if '南海路四十七號' in addr:venue='國立臺灣藝術教育館 · '+venue
    if '龍崎光節' in title:cat='大型節慶'
    start=(x.get('time') or e['startDate'])[:10].replace('/','-')
    end=(x.get('endTime') or e['endDate'])[:10].replace('/','-')
    if end<start or (dt.date.fromisoformat(end)-dt.date.fromisoformat(start)).days>365:continue
    rows.append(['moc-'+e['UID']+'-'+start+'-'+city+'-'+venue,cat,title,city,venue,start,end,link])
 return rows
if __name__=='__main__':
 result={}
 for row in collect():
  key,cat,title,city,venue,start,end,link=row
  assert city in cities and link.startswith('https://') and dt.date.fromisoformat(start)<=dt.date.fromisoformat(end)
  if end<today.isoformat():continue
  result.setdefault((re.sub(r'\W','',title),city,start),row)
 rows=list(result.values())
 assert rows and len({r[0] for r in rows})==len(rows)
 print(len(rows),'records')
 Path('events.js').write_text('const catalog = '+json.dumps(rows,ensure_ascii=False,indent=1).replace('<',r'\u003c')+';\n',encoding='utf8')
