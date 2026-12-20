from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
from urllib.request import Request,urlopen
from datetime import date,timedelta
import re,json,os
from html import unescape
a=Path('assets')
owner='Samuel-Taiwo4'
def fetch(url):
 headers={'User-Agent':'MTS-profile-stats'}
 with urlopen(Request(url,headers=headers),timeout=30) as res:
  return res.read().decode()
r=[]
for page in range(1,101):
 batch=json.loads(fetch(f'https://api.github.com/users/{owner}/repos?per_page=100&page={page}'))
 r.extend(batch)
 if len(batch)<100:break
if not r: raise ValueError('No repositories returned')
html=unescape(fetch(f'https://github.com/users/{owner}/contributions'))
days=dict(re.findall(r'data-date="([\d-]+)"[^>]*id="(contribution-day-component-[\d-]+)"',html))
tips=dict(re.findall(r'for="(contribution-day-component-[\d-]+)"[^>]*>\s*(No|[\d,]+) contributions? on',html))
dates=sorted(days)
if len(days)<365 or any(i not in tips for i in days.values()):
 raise ValueError('Incomplete calendar. Retaining existing cards.')
counts=[int(tips[days[d]].replace(',','').replace('No','0')) for d in dates[-365:]]
today=date.fromisoformat(dates[-1])
streak=best=0
for value in counts:
 streak=streak+1 if value else 0
 best=max(streak,best)
n=len(r);stars=sum(x['stargazers_count'] for x in r);nb=sum(x['language']=='Jupyter Notebook' for x in r)
g='#10382f';w='#fff8e9';gold='#efc67f';m='#bbd7cc';ink='#113b34'
def card(bg):
 global im,d
 im=Image.new('RGBA',(1440,800));d=ImageDraw.Draw(im);d.rounded_rectangle((1,1,1438,798),54,bg,outline='#bba579',width=3)
def t(x,y,s,size,c,f='segoeuib',anchor='lm'):
 d.text((x*2,y*2),str(s),c,ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size*2),anchor=anchor)
def bar(x,y,b,h,c,rad=5):d.rounded_rectangle((x*2,y*2,(x+b)*2,(y+h)*2),rad*2,c)
def save(k):
 im.resize((900,500),Image.Resampling.LANCZOS).save(a/(k+'.png'))
card(g)
t(38,43,'GITHUB   /   CONTRIBUTIONS',20,gold);t(682,43,'↗',30,gold,'seguisym','rm')
t(36,132,sum(counts),76,w,'georgia');t(36,205,'contributions',29,w)
t(38,249,'Past 365 days',21,m,'segoeui')
week=counts[-7:]
for j,v in enumerate(week):
 x=332+50*j;h=round(132*v/max(1,max(week)))
 bar(x,250-h,34,h+3,gold if v==max(week) and v else '#78bcaa',3)
 t(x+17,230-h,v,16,w,'segoeuib','mm')
 t(x+17,275,(today-timedelta(days=6-j)).strftime('%a'),16,m,'segoeui','mm')
bar(38,307,644,1,'#40665a',0);t(38,351,'Longest streak',24,m,'segoeui');t(682,351,str(best)+' day'+('s' if best!=1 else ''),26,w,'segoeuib','rm')
save('activity')
card('#faf4e7')
t(38,43,'GITHUB   /   REPOS     •     '+today.strftime('%d %b %Y')+'',20,g);t(682,43,'↗',30,g,'seguisym','rm')
t(36,132,n,94,g,'georgia');t(36,205,'public repositories',29,g)
t(680,133,'★  '+str(stars),49,g,'seguisym','rm');t(680,205,'stars earned',24,g,'segoeui','rm')
bar(39,244,642,24,'#ded5c1')
if nb:bar(39,244,round(642*nb/n),24,g)
bar(39,308,18,18,g);t(70,316,'Jupyter Notebook',23,g);t(680,316,nb,24,g,'segoeuib','rm')
bar(39,352,18,18,'#ded5c1');t(70,360,'Other or unclassified',22,g,'segoeui');t(680,360,n-nb,24,g,'segoeuib','rm')
save('repositories')
print(n, stars, nb, sum(counts),best,today)

