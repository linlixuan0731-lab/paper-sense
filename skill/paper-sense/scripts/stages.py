"""One session, two authoring passes and a protected publication step."""
import argparse
import contextlib
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import tempfile
import time
from claims import fields, tagged
from build import build
from validate import require, OUTCOMES

def unique(items):
    result={}
    for k,v in items:
        require(k not in result,'Duplicate key '+k)
        result[k]=v
    return result

def read(p):
    return json.loads(p.read_text(encoding='utf8'),object_pairs_hook=unique)

def update(data,patch):
    for key,value in patch.items():
        if isinstance(value,dict) and isinstance(data.get(key),dict):
            update(data[key],value)
        else:
            data[key]=value

def fingerprint(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def listing(names,row):
    return list(fields(names,row).values())

def assess(x):
    require(not set(x).intersection(('sections','headline','profile','lead_copy')),'Keep all publishable copy in copy.json')
    require(x.get('language') and x.get('review') and x.get('fit') in ('standalone','supporting','defer'),'Supply language, fit and review')
    out=['FRAMING']
    problems=[]
    for key,names in [('paper','title version status'),('questions','public field study'),('context','search cutoff findings significance reporting_search')]:
        x[key]=listing(names,x[key])
        out.extend(x[key] if key!='context' else x[key][2:4])
    for k,names in [('sources','title location access role relationship'),('evidence','source locator basis finding scope'),('claims','claim evidence outcome reason boundary')]:
        require(isinstance(x.get(k),dict) and x[k],f'Missing {k}')
        for name,row in x[k].items():
            x[k][name]=listing(names,row)
    src=x['sources'];ev=x['evidence'];cs=x['claims']
    require('P' in src and src['P'][2]!='metadata','Need primary text P')
    for k,v in ev.items():
        if v[0] not in src: problems.append(k+' unknown source '+str(v[0]))
    for k,v in cs.items():
        if isinstance(v[1],str):v[1]=[v[1]]
        if not v[1] or not set(v[1])<=set(ev):problems.append(k+' check evidence '+str(v[1]))
        if v[2].lower() not in OUTCOMES or not all(v):problems.append(k+' check outcome and boundary')
    out.append('ARGUMENT')
    for i,a in enumerate(x['argument']):
        if isinstance(a,dict):
            a=listing('question role claim contribution'+(' depends_on' if 'depends_on' in a else ''),a)
        if len(a)==5 and isinstance(a[3],list) and isinstance(a[4],str):
            a[3],a[4]=a[4],a[3]
        if len(a) not in [4,5] or a[2] not in cs or not isinstance(a[3],str):
            problems.append('Check step A'+str(i+1))
        else:out.append(f'A{i+1} {a[2]} {a[3]}')
        x['argument'][i]=a
    require(x['argument'],'Missing argument')
    for i,r in enumerate(x.get('leads',[])):
        x['leads'][i]=listing('question relation discovery connection insight',r)
    for i,r in enumerate(x.get('retain',[])):
        row=listing('text claims reason',r)
        if isinstance(row[1],str):row[1]=[row[1]]
        x['retain'][i]=row
    require(not problems,' / '.join(problems))
    out.append('CLAIMS · reason → boundary')
    for k,(claim,ids,outcome,reason,boundary) in cs.items():
        out.append(f"{k} [{','.join(ids)}] {claim} ({outcome}) {reason} → {boundary}")
    out.append('EVIDENCE · consult research.json for scope before reusing numbers')
    out.extend(f'{k} {s} {loc} · {finding} [{scope}]' for k,(s,loc,basis,finding,scope) in ev.items())
    out.extend(['SIGNIFICANCE',x['context'][3],'EDITORIAL',x['fit'],x['review']])
    out.extend(' / '.join([a,c,d,e]) for a,b,c,d,e in x.get('leads',[]))
    return '\n'.join(out)

def combine(base,copy):
    require(set(copy)<=set('headline profile sections lead_copy'.split()),'Copy may only set headline, profile, sections, lead_copy')
    d={**base,**copy}
    leads=d.get('leads',[])
    ps=d.pop('lead_copy',[])
    require(len(ps)==len(leads),'One lead_copy paragraph per selected question')
    d['leads']=[r+[p] for r,p in zip(leads,ps)]
    errors=[]
    def check(k,v,title=False):
        try:
            return tagged(v,d,title)
        except (IndexError,TypeError,ValueError,KeyError) as exc:
            errors.append(f'{k}: {exc}')
            return []
    check('headline',d['headline'],True)
    for k,groups in d['sections'].items():
        if isinstance(groups,str):groups=[groups]
        for j,line in enumerate(groups):
            check(f'{k}[{j}]',line[1] if k=='terms' else line)
    for j,p in enumerate(ps):check(f'lead_copy[{j}]',p)
    require(not errors,'\n'.join(errors))
    return d

def run(mode,folder,patch=None):
    start=time.perf_counter()
    require(folder.is_dir() and not folder.is_symlink(),'Use a real run directory')
    final=folder/'final'
    require(not final.exists() and not final.is_symlink(),'Already published. Choose another run.')
    research=read(folder/'research.json')
    view=assess(research)
    lock=folder/'.assessment'
    gate=folder/'.review'
    stamp=fingerprint(research)
    require(not lock.is_symlink() and not gate.is_symlink(),'Unsafe checkpoint')
    if mode=='assess':
        lock.write_text(stamp)
        print(view)
    else:
        require(lock.is_file() and lock.read_text()==stamp,'Reassess changed research')
        copy=read(folder/'copy.json')
        if patch:
            require(mode=='publish','Patch at publication only')
            update(copy,read(patch))
        data=combine(research,copy)
        with tempfile.TemporaryDirectory(dir=folder) as tmp:
            path=Path(tmp)/'draft.json'
            path.write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
            pair=Path(tmp)/'pair'
            log=io.StringIO()
            with contextlib.redirect_stdout(log):build(path,pair)
            print(log.getvalue().splitlines()[0])
            record=read(pair/'evidence.json')
            if mode=='review':
                print('READ ALONE · title, abstract, bold findings, significance and verdict')
                seen=set()
                for r in record['decisions']:
                    k=r.get('section')
                    if k in ('headline','glance','matters','verdict') or (k=='findings' and r['sentence']==1):
                        print(r['id'],r['text'])
                        for c in r['claims']:
                            if c not in seen:
                                print(' ↳',c,research['claims'][c][-1])
                                seen.add(c)
                print('Audit the isolated reading against these boundaries. Check the rest of copy.json in context. Patch material issues together. Do not edit for counts alone.')
                gate.write_text(fingerprint([stamp,copy]))
            else:
                require(gate.is_file() and gate.read_text()==fingerprint([stamp,read(folder/'copy.json')]),'Review the base copy first')
                pair.rename(final)
                print('Published',final.resolve(),len(record['assessments']),'claims')
    print('PAPER_SENSE_STAGE',mode,'OK',round(time.perf_counter()-start,5),'s',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['assess','review','publish'])
    p.add_argument('folder',type=Path)
    p.add_argument('--patch',type=Path)
    args=p.parse_args()
    try:run(args.mode,args.folder,args.patch)
    except (OSError,TypeError,KeyError,ValueError,AttributeError,IndexError) as exc:
        sys.exit(f'{args.mode} blocked: {exc}')
