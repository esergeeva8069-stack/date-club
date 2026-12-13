import requests,json
from bs4 import BeautifulSoup
from datetime import datetime,timezone
from pathlib import Path
url='https://t.me/s/nizhny800'
r=requests.get(url,timeout=30,headers={'User-Agent':'Mozilla/5.0'})
r.raise_for_status()
soup=BeautifulSoup(r.text,'html.parser')
posts=[]
for msg in soup.select('.tgme_widget_message'):
    body=msg.select_one('.tgme_widget_message_text')
    time=msg.select_one('time[datetime]')
    post=msg.get('data-post','')
    if not body or not time or not post.startswith('nizhny800/'): continue
    text=body.get_text('\n',strip=True)
    if not text: continue
    posts.append(dict(text=text[:1800],published=time['datetime'],url='https://t.me/'+post))
if not posts: raise RuntimeError('No public posts found; preserving previous feed')
Path('events.json').write_text(json.dumps({'updated':datetime.now(timezone.utc).isoformat(),'posts':posts[::-1]},ensure_ascii=False,indent=2),encoding='utf-8')
