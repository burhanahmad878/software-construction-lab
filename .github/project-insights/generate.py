"""Generate repository analytics from GitHub API and checked-out default-branch history."""
import datetime as dt
import html
import json
import os
from pathlib import Path
import subprocess
import urllib.request

OUT = Path('docs/project-insights/dashboard.svg')
UTC = dt.timezone.utc
COLORS = ['#60a5fa','#a78bfa','#34d399','#fbbf24','#f472b6','#22d3ee','#94a3b8']
SUBJECT = 'Refresh project insights [skip ci]'

def api(repo, endpoint=''):
    req = urllib.request.Request('https://api.github.com/repos/'+repo+endpoint,
        headers={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN'], 'Accept':'application/vnd.github+json', 'X-GitHub-Api-Version':'2022-11-28', 'User-Agent':'repository-insights'})
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

def weeks(records, today):
    monday = today - dt.timedelta(days=today.weekday())
    start = monday - dt.timedelta(weeks=11)
    counts = [0]*12
    for line in records.splitlines():
        parts = line.split('\t',2)
        if len(parts)!=3: continue
        stamp, email, subject = parts
        if '[bot]' in email.lower() or subject == SUBJECT: continue
        try: date = dt.datetime.fromisoformat(stamp).astimezone(UTC).date()
        except ValueError: continue
        if start <= date <= today: counts[(date-start).days//7] += 1
    return [start+dt.timedelta(weeks=i) for i in range(12)], counts

def text(x,y,value,size=15,color='#cbd5e1',weight=400,anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{html.escape(str(value))}</text>'

def rect(x,y,w,h,fill,rx=8):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'

def render(meta, languages, dates, counts, today):
    p=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="530" viewBox="0 0 960 530" role="img" aria-labelledby="title"><title id="title">Repository insights: language distribution and weekly commit activity</title>', '<g font-family="Arial, Helvetica, sans-serif">',rect(0,0,960,530,'#0f172a',18),text(28,41,'PROJECT INSIGHTS',23,'#e2e8f0',700),text(28,66,meta['name'],16,'#93c5fd'),text(932,41,'Updated '+today.isoformat()+' UTC',12,'#94a3b8',400,'end')]
    for i,(label,value) in enumerate([('Stars',meta['stargazers_count']),('Forks',meta['forks_count']),('Open issues + PRs',meta['open_issues_count']),('12-week commits',sum(counts))]):
        x=28+i*229; p += [rect(x,85,217,79,'#1e293b'),text(x+15,110,label,13,'#a5b4fc'),text(x+15,145,value,30,'#f1f5f9',700)]
    p += [rect(28,180,438,304,'#172237',12),rect(480,180,452,304,'#172237',12),text(48,213,'Language distribution',18,'#e2e8f0',700),text(500,213,'Weekly commit activity',18,'#e2e8f0',700)]
    data=sorted(((k,v) for k,v in languages.items() if isinstance(v,int) and v>0),key=lambda x:(-x[1],x[0]))
    total=sum(v for _,v in data)
    if len(data)>7: data=data[:6]+[('Other',sum(v for _,v in data[6:]))]
    if total:
        pos=48.0
        for i,(name,value) in enumerate(data):
            w=398*value/total
            p.append(rect(round(pos,3),232,round(w,3),12,COLORS[i],0)); pos+=w
            y=270+i*28
            p += [rect(48,y-11,10,10,COLORS[i],2),text(68,y,name,14),text(445,y,f'{100*value/total:.1f}%',14,'#e2e8f0',400,'end')]
    else: p.append(text(48,264,'No language data reported by GitHub.',14,'#94a3b8'))
    maxval=max(1,max(counts,default=0)); base=430; height=169
    for n in range(5):
        y=base-height*n/4; p.append(f'<path d="M524 {y}H908" stroke="#334155" stroke-width="1"/>')
        p.append(text(518,y+4,f'{maxval*n/4:g}',10,'#94a3b8',400,'end'))
    for i,c in enumerate(counts):
        x=532+i*31; h=height*c/maxval
        if c: p.append(rect(x,round(base-h,2),19,round(h,2),COLORS[1] if i==11 else COLORS[0],3))
        if i in (0,3,6,9,11): p.append(text(x+9,449,dates[i].strftime('%m/%d'),10,'#94a3b8',400,'middle'))
    p += [text(500,471,'UTC weeks • current week may be incomplete',11,'#94a3b8'),text(28,510,'Source: GitHub repository API and default-branch history • bot analytics commits excluded',12,'#94a3b8'),'</g></svg>']
    return '\n'.join(p)+'\n'

def main():
    repo=os.environ['GITHUB_REPOSITORY']
    meta=api(repo)
    if meta.get('private') or meta.get('visibility')!='public':
        print('Skipping non-public repository.'); return
    languages=api(repo,'/languages')
    today=dt.datetime.now(UTC).date()
    records=subprocess.check_output(['git','log','--format=%aI%x09%ae%x09%s','HEAD'],text=True,encoding='utf-8',errors='replace')
    dates,counts=weeks(records,today)
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(render(meta,languages,dates,counts,today),encoding='utf-8')

if __name__=='__main__': main()
