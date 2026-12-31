"""Claim-centred copy, local updates and exact text anchors."""
import hashlib
import re
from copy import deepcopy
from validate import require

def fields(names,row):
    keys=names.split()
    if isinstance(row,dict):
        require(set(row)==set(keys),f'Expected keys {keys}, got {list(row)}')
        return {k:row[k] for k in keys}
    require(isinstance(row,list) and len(row)==len(keys),f'Expected {keys}, got {str(row)[:65]}')
    return dict(zip(keys,row))

def split_refs(refs, x):
    pairs={}
    for ref in refs.split(','):
        key,sep,subset=ref.strip().partition(':')
        require(key in x['claims'],f'Unknown claim {key}')
        pool=x['claims'][key][1]
        chosen=[i.strip() for i in subset.split('+')] if sep else pool
        require(chosen and set(chosen)<=set(pool),f'Check evidence for {ref}')
        pairs[key]=list(dict.fromkeys(pairs.get(key,[])+chosen))
    return pairs

def tagged(line,x,headline=False):
    require(isinstance(line,str),'Expected tagged prose')
    groups=[]
    pos=0
    for match in re.finditer(r'([^{}]+)\{([^{}]+)\}',line.strip()):
        require(match.start()==pos,'Malformed marker')
        pos=match.end()
        text=match[1].strip()
        require(text,'Empty span')
        pairs=split_refs(match[2],x)
        span=dict(text=text,links=pairs)
        if groups and (headline or groups[-1][0].rstrip('*')[-1] not in '.?!。？！'):
            g=groups[-1]
            g[0]+=('' if x['language']=='zh' else ' ')+text
            g[1]=list(dict.fromkeys(g[1]+list(pairs)))
            g[2]=list(dict.fromkeys(g[2]+sum(pairs.values(),[])))
            g[3].append(span)
        else:
            groups.append([text,list(pairs),list(dict.fromkeys(sum(pairs.values(),[]))),[span]])
    require(groups and pos==len(line.strip()),'End each sentence with {claim ID}: '+line[-65:])
    for text,_,_,_ in groups:
        if not headline:
            require(text.rstrip('*')[-1] in '.?!。？！','Missing terminal punctuation: '+text[:60])
            require(not re.search(r'[。！？](?![”’])|[!?]\s',text.rstrip('*')[:-1]),'Separate sentence markers: '+text[:60])
    return groups

def prepare(draft):
    x=deepcopy(draft)
    for k,keys in [('sources','title location access role relationship'),('evidence','source locator basis finding scope'),('claims','claim evidence outcome reason boundary')]:
        for name,row in x[k].items():
            x[k][name]=list(fields(keys,row).values())
    for i,a in enumerate(x['argument']):
        if isinstance(a,dict):
            keys='question role claim contribution'+(' depends_on' if 'depends_on' in a else '')
            x['argument'][i]=list(fields(keys,a).values())
    head=None
    if '{' in x['headline']:
        head=tagged(x['headline'],x,True)[0]
        x['headline']=head[0]
    for key,groups in x['sections'].items():
        if isinstance(groups,str):
            groups=x['sections'][key]=[groups]
        for j,g in enumerate(groups):
            if isinstance(g,str):
                groups[j]=tagged(g,x)
            elif key=='terms' and isinstance(g[1],str):
                groups[j]=[g[0],*tagged(g[1],x)]
    for i,lead in enumerate(x.get('leads',[])):
        lead=list(fields('question relation discovery connection insight paragraph',lead).values())
        if isinstance(lead[5],str):
            lead[5]=tagged(lead[5],x)
        x['leads'][i]=lead
    return x,head

def anchors(d,brief):
    d['brief_sha256']=hashlib.sha256(brief.encode()).hexdigest()
    reverse={c['id']:[] for c in d['assessments']}
    pos=0
    for t in d['decisions']:
        for c in t['claims']:
            reverse[c].append(t['id'])
        if t['action']=='retain':
            continue
        i=brief.index(t['text'],pos)
        pos=i+len(t['text'])
        t['offset']=[i,pos]
        cursor=i
        for span in t.get('spans',[]):
            s=brief.index(span['text'],cursor,pos)
            cursor=s+len(span.pop('text'))
            span['offset']=[s,cursor]
    d['claim_decisions']=reverse
