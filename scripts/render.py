#!/usr/bin/env python3
"""render.py : makes the charts, the CSV tables and the numbers in README.md from data/latest/aggregate.json. Standard library only; the same data gives the same files."""
import json,os,csv,html,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P=lambda *a:os.path.join(R,*a)
CSS='<style>text{font:13px system-ui,Arial,sans-serif;fill:#24292f}.t{font-size:16px;font-weight:600}.s{fill:#57606a}.b{fill:#0b6bcb}.b2{fill:#c2570c}.g{stroke:#d0d7de}.l{fill:none;stroke:#0b6bcb;stroke-width:2}.l2{fill:none;stroke:#c2570c;stroke-width:2;stroke-dasharray:6 3}.bg{fill:#fff}@media(prefers-color-scheme:dark){text{fill:#e6edf3}.s{fill:#9da7b1}.b{fill:#58a6ff}.b2{fill:#f0883e}.g{stroke:#30363d}.l{stroke:#58a6ff}.l2{stroke:#f0883e}.bg{fill:#0d1117}}</style>'
n=lambda v:format(v,',')
def short(v): return '%.1fM'%(v/1e6) if v>=1e6 else '%dK'%round(v/1e3) if v>=1e4 else n(v)
def svg(f,title,desc,h,body):
    open(P('charts',f),'w',encoding='utf8').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 %d" role="img" aria-labelledby="a b"><title id="a">%s</title><desc id="b">%s</desc>%s<rect class="bg" width="800" height="%d"/><text class="t" x="20" y="28">%s</text>%s</svg>\n'%(h,html.escape(title),html.escape(desc),CSS,h,html.escape(title),body))
def bars(f,title,rows,note):
    m=max(v for _,v in rows); b='<text class="s" x="20" y="48">%s</text>'%html.escape(note)
    for i,(k,v) in enumerate(rows):
        y=66+i*24; k2=k if len(k)<31 else k[:28]+'…'; b+='<text x="250" y="%d" text-anchor="end">%s</text><rect class="b" x="258" y="%d" width="%.1f" height="16" rx="2"/><text x="%.1f" y="%d">%s</text>'%(y+13,html.escape(k2),y,max(1,440*v/m),264+440*v/m,y+13,n(v))
    svg(f,title,'; '.join('%s: %s'%(k,n(v)) for k,v in rows),80+24*len(rows),b)
def lines(f,title,x,series,note,zero=True):
    m=max(max(s[1]) for s in series) or 1; lo=0 if zero else min(min(s[1]) for s in series); m=max(m,lo+1); X=lambda i:70+700*i/max(1,len(x)-1); Y=lambda v:270-200*(v-lo)/(m-lo); b='<text class="s" x="20" y="48">%s</text>'%html.escape(note)
    for i in range(5): v=lo+(m-lo)*i/4; b+='<line class="g" x1="70" x2="770" y1="%.1f" y2="%.1f"/><text class="s" x="64" y="%.1f" text-anchor="end">%s</text>'%(Y(v),Y(v),Y(v)+4,short(int(v)) if zero else '%.2fM'%(v/1e6))
    for i in sorted({0,len(x)//2,len(x)-1}): b+='<text class="s" x="%.1f" y="290" text-anchor="%s">%s</text>'%(X(i),'end' if i and i==len(x)-1 else 'middle',x[i])
    for j,(name,v) in enumerate(series): b+='<polyline class="%s" points="%s"/><line class="%s" x1="%d" x2="%d" y1="312" y2="312"/><text x="%d" y="316">%s</text>'%(('l','l2')[j],' '.join('%.1f,%.1f'%(X(i),Y(a)) for i,a in enumerate(v)),('l','l2')[j],70+j*260,98+j*260,106+j*260,html.escape(name))
    svg(f,title,'%s to %s. '%(x[0],x[-1])+' '.join('%s: last value %s.'%(k,n(v[-1])) for k,v in series),330,b)
def table(f,rows):
    with open(P('data/latest',f),'w',newline='',encoding='utf8') as h: w=csv.writer(h,lineterminator='\n'); w.writerow(list(rows[0])); w.writerows([list(r.values()) for r in rows])
def main():
    o=json.load(open(P('data/latest/aggregate.json'))); r=o['records']; u=o['different_problems']; c=o['coverage']; v=o['verification']; day='As of '+o['snapshot_date']
    bars('subjects.svg','Records by subject',[(x['name'],x['records']) for x in o['subjects']],day+', records with a known calculator, rounded to 100')
    bars('calculators.svg','Calculators with the most records',[(x['name'],x['records']) for x in o['calculators_top'] if x['name']!='Other'],day+', rounded to 100')
    lines('daily.svg','Records saved each day',[x['date'] for x in o['daily']],[('Records',[x['records'] for x in o['daily']])],'Last 90 full days, UTC')
    bars('coverage.svg','How complete the records are',[('All records',r['total']),('Calculator known',c['records_with_calculator']),('Pattern known',c['records_with_pattern'])],day+', exact counts')
    bars('different.svg','Different and repeated problems',[('All records',r['total']),('Different problems',u['count'])],day+', exact counts')
    bars('years.svg','Records saved each year',[(x['year'],x['records']) for x in o['years']],'By UTC year, rounded to 100. The last year is not finished until December 31')
    H=[(a['date'],int(a['total_records'])) for a in csv.DictReader(open(P('data/history/total_records.csv')))]
    if len(H)>1: lines('growth.svg','Total saved records, night by night',[a for a,_ in H],[('Total records',[b for _,b in H])],'Exact count each night. The scale does not start at zero',zero=False)
    table('subjects.csv',o['subjects']); table('calculators_top.csv',o['calculators_top']); table('daily.csv',o['daily']); table('years.csv',o['years'])
    pct=lambda a:'%.1f%%'%(100*a)
    T=[('Saved records',n(r['total']),'Exact count. '+r['note']),('Added in 7, 30 and 90 days','%s · %s · %s'%(n(r['added_7_days']),n(r['added_30_days']),n(r['added_90_days'])),'Full days, UTC'),
       ('Different problems',n(u['count']),'Exact count. Capital letters and spaces are ignored'),('Repeated records',pct(u['share_repeated']),'Records whose problem was already saved'),
       ('Records with a known calculator',pct(c['share']),'%s calculators. Doubtful old labels left out'%n(o['calculators_with_records'])),('Records with a known PatternIQ™ pattern',pct(c['pattern_share']),'Most searches have saved one only since December 2026')]
    if v: T+=[('Regression tests passed','%s of %s'%(n(v['passed']),n(v['planned'])),'[math-verification](https://github.com/mathcelebrity/math-verification/tree/%s), %s. This is a test list, not the stored records'%(v['source_commit'],v['report_as_of_utc'][:10])),('Calculator page time, median',n(v['speed']['median_us'])+' µs','%d problems, %s. Whole page program, not the mathematics alone'%(v['speed']['cases'],v['speed']['report_as_of_utc'][:10]))]
    names={'solution_steps':'Solution steps per problem','word_or_symbolic':'Word problems and symbolic problems','difficulty':'Difficulty','independently_verified_records':'Independently verified records'}
    T+=[(names[k],'not measured',x['reason']) for k,x in o['not_measured'].items()]
    md='**Data as of %s** · updated every night\n\n| Measure | Value | How it is measured |\n|---|---|---|\n'%o['data_as_of_utc']+'\n'.join('| %s | %s | %s |'%t for t in T)
    if len(H)>1: md+='\n\n![Line: total saved records, one point for each night](charts/growth.svg)'
    s=open(P('README.md'),encoding='utf8').read(); s=re.sub(r'(<!-- numbers -->).*?(<!-- /numbers -->)',lambda m:m[1]+'\n'+md+'\n'+m[2],s,flags=re.S); open(P('README.md'),'w',encoding='utf8').write(s)
if __name__=='__main__': main()
