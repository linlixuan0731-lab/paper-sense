"""Render a compact editorial record into a validated pair. Python 3.9+."""
import json
import sys
import tempfile
from pathlib import Path
from locale_brief import EN, ZH, KEYS
from validate import check_run, require

from claims import fields as obj, prepare, anchors

def render(draft):
    x,head=prepare(draft)
    lang=x['language']
    labels={'en':EN,'zh':ZH}.get(lang,x.get('labels'))
    require(labels and len(labels)==19,'Missing labels')
    d=dict(schema_version=3, language=lang, generator='paper-sense/0.9.1')
    if lang not in ('en','zh'):
        d['labels']=labels
    d['paper']=dict(source='P',**obj('title version status',x['paper']))
    ctx=d['context']=obj('search cutoff findings significance reporting_search',x['context'])
    ctx.update(reporting=[], sources=[s for s in x['sources'] if s!='P'])
    src=x['sources']
    d['sources']=[dict(id=k,**obj('title location access role relationship',v)) for k,v in src.items()]
    ev=x['evidence']
    d['evidence']=[dict(id=k,**obj('source locator basis finding scope',v)) for k,v in ev.items()]
    d['questions']=obj('public field study',x['questions'])
    claims=x['claims']
    d['assessments']=[dict(id=k,**obj('claim evidence outcome reason boundary',v)) for k,v in claims.items()]
    steps=d['argument']=[]
    for i,row in enumerate(x['argument'],1):
        steps.append(dict(id=f'A{i}', depends_on=row[4] if len(row)==5 else ([f'A{i-1}'] if i>1 else []),
                          **obj('question role claim contribution',row[:4])))
    decisions=d['decisions']=[]
    d['candidates']=[]
    reverse={k:[] for k in src}
    out=['# '+labels[15],'## '+x['headline'],'*Paper Sense*','**'+labels[16]+'**  \n'+x['profile']]
    paragraphs={}
    def sentence(row,key,para=1,number=1):
        require(2<=len(row)<=4, 'Expected [text,claims,optional evidence]')
        text,cs=row[:2]
        pool=list(dict.fromkeys(e for c in cs for e in claims[c][1]))
        es=row[2] if len(row)>=3 else pool
        require(es and set(es)<=set(pool),f'{key}: check evidence for {text[:50]}')
        sids=list(dict.fromkeys(ev[e][0] for e in es))
        for sid in sids:
            if key!='headline' and (sid!='P' or (key=='reading' and src[sid][1].startswith('http'))):
                text+=f' [{sid}]({src[sid][1]})'
        ident=f'D{len(decisions)+1:03}'
        for sid in sids:
            reverse[sid].append(ident)
        decisions.append(dict(id=ident,action='include',text=text,claims=cs,evidence=es,
                              section=key,paragraph=para,sentence=number,
                              spans=row[3] if len(row)>3 else [dict(text=row[0].strip('*'),links={c:[e for e in es if e in claims[c][1]] for c in cs})]))
        return text
    if head:
        sentence(head,'headline')
    for i,key in enumerate(KEYS):
        if i in (1,3,5,7):
            out.append('## '+labels[{1:11,3:12,5:13,7:14}[i]])
        rows=x['sections'].get(key,[])
        if key=='leads':
            rows=[v[5] for v in x.get('leads',[])]
        if not rows and key in ('team','terms','leads'):
            continue
        require(rows,'Missing '+key)
        if key!='note':
            out.append('### '+labels[i])
        parts=paragraphs[key]=[]
        for j,group in enumerate(rows):
            prefix=''
            if key=='terms':
                prefix='| '+group[0]+' | '
                group=group[1:]
            if key=='leads':
                q,relation,discovery,connection,insight,_=x['leads'][j]
                prefix='**'+q+'** '
                start=len(decisions)
            if key=='findings':
                group[0]=['**'+group[0][0].strip('*')+'**',*group[0][1:]]
            part=prefix+' '.join(sentence(row,key,j+1,n) for n,row in enumerate(group,1))
            if key=='leads':
                refs=list(dict.fromkeys(ev[e][0] for t in decisions[start:] for e in t['evidence'] if ev[e][0]!='P'))
                d['candidates'].append(dict(question=q,relation=relation,reason=connection,selected=True,sources=refs))
                ctx['reporting'].append(dict(question=q,discovery=discovery,connection=connection,insight=insight,sources=refs))
            if key=='terms':
                part+=' |'
            parts.append(part)
        if key=='terms':
            out.append(f'| {labels[17]} | {labels[18]} |\n| --- | --- |\n'+'\n'.join(parts))
        elif key=='note':
            out.append('*'+labels[10]+' — '+' '.join(parts)+'*')
        else:
            out.extend(parts)
    for row in x.get('rejected',[]):
        d['candidates'].append(dict(selected=False,**obj('question relation reason sources',row)))
    for row in x.get('retain',[]):
        decisions.append(dict(id=f'D{len(decisions)+1:03}',action='retain',**obj('text claims reason',row)))
    d['editorial']=dict(fit=x['fit'],review=x['review'],text='\n\n'.join(paragraphs['verdict']),
                        claims=list(dict.fromkeys(c for t in decisions if t.get('section')=='verdict' for c in t['claims'])))
    d['source_decisions']=reverse
    brief='\n\n'.join(out)+'\n'
    anchors(d,brief)
    return brief,d

def build(path,dest):
    require(not dest.exists(),'Use a new output directory')
    brief,data=render(json.loads(path.read_text(encoding='utf8')))
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        folder=Path(tmp)/dest.name
        folder.mkdir()
        (folder/'research-brief.md').write_text(brief,encoding='utf8')
        (folder/'evidence.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
        check_run(folder,True)
        folder.rename(dest)

if __name__=='__main__':
    try:
        build(Path(sys.argv[1]),Path(sys.argv[2]))
    except (ValueError,KeyError,TypeError,OSError,IndexError,AttributeError) as exc:
        sys.exit(f'Check draft field or ID: {exc}')
