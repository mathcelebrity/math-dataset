#!/usr/bin/env python3
"""validate.py FILE [PREVIOUS] : refuses a data file that has the wrong shape, does not add up, is out of date order, or holds anything but approved fields."""
import json,sys,re,datetime
TOP={'schema_version','snapshot_date','data_as_of_utc','last_success_utc','records','different_problems','coverage','subjects','calculators_top','calculators_with_records','daily','years','not_measured','verification'}
def check(o,prev=None):
    e=[]; bad=lambda c,m:e.append(m) if c else None
    bad(set(o)!=TOP,'fields differ from the approved list: %s'%sorted(set(o)^TOP))
    if e: return e
    r=o['records']; c=o['coverage']; u=o['different_problems']
    bad(o['schema_version']!='1.0','schema version'); bad(o['data_as_of_utc'][:10]!=o['snapshot_date'],'dates differ')
    bad(not 0<=r['added_7_days']<=r['added_30_days']<=r['added_90_days']<=r['total'],'growth out of range'); bad(sum(x['records'] for x in o['daily'])!=r['added_90_days'],'the days do not add up')
    bad(not 0<=c['records_with_pattern']<=c['records_with_calculator']<=r['total'],'coverage out of range')
    bad(abs(c['share']-c['records_with_calculator']/r['total'])>1e-3,'share')
    bad(not 0<u['count']<=r['total'] or abs(u['share_different']-u['count']/r['total'])>1e-3,'different problems out of range')
    s=sum(x['records'] for x in o['subjects']); bad(abs(s-c['records_with_calculator'])>1000+100*len(o['subjects']),'subjects do not add up')
    for k in('subjects','calculators_top'):
        for x in o[k]: bad(set(x)!={'name','records'} or x['records']<1000 or x['records']%100,'group too small or not rounded: %s'%x)
    bad(len(o['daily'])!=90,'90 days expected'); d=[x['date'] for x in o['daily']]; bad(d!=sorted(set(d)),'days out of order')
    for k,x in o['not_measured'].items(): bad(x.get('value') is not None or not x.get('reason'),k+' needs an empty value and a reason')
    v=o['verification']
    if v:
        bad(v['passed']+v['failed']+v['errors']+v['skipped']+v['missing']!=v['planned'],'test counts'); bad(not re.match(r'^[0-9a-f]{40}$',v['source_commit'] or ''),'source commit')
        bad(not 0<v['speed']['median_us']<=v['speed']['p95_us'],'speed')
    t=json.dumps(o); bad(re.search(r'[\w.]+@[\w-]+\.\w|\b\d{1,3}(\.\d{1,3}){3}\b|/home/|BEGIN [A-Z ]*PRIVATE|password',t),'looks like private data')
    if prev:
        a,b=prev['records']['total'],r['total']; bad(o['snapshot_date']<prev['snapshot_date'],'older than the published file')
        days=max(1,(datetime.date(*map(int,o['snapshot_date'].split('-')))-datetime.date(*map(int,prev['snapshot_date'].split('-')))).days)
        bad(b<a*.999 or b>a+days*1000000,'unusual change in the total: %d to %d'%(a,b))
    return e
if __name__=='__main__':
    e=check(json.load(open(sys.argv[1])),json.load(open(sys.argv[2])) if len(sys.argv)>2 else None)
    print('\n'.join('STOPPED: '+x for x in e) or 'valid'); sys.exit(bool(e))
