"""Retrieve matching spans with their evidence, source and judgement."""
import sys
import json
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from validate import check_run,require

def trace(folder,query):
    with redirect_stdout(StringIO()):
        check_run(folder,True)
    d=json.loads((folder/'evidence.json').read_text(encoding='utf8'))
    text=(folder/'research-brief.md').read_text(encoding='utf8')
    def index(key):
        return {v['id']:v for v in d[key]}
    claims=index('assessments')
    evidence=index('evidence')
    sources=index('sources')
    items=[]
    for t in d['decisions']:
        if t['action']=='retain':
            continue
        for s in t.get('spans',[dict(links={c:[i for i in t['evidence'] if i in claims[c]['evidence']] for c in t['claims']})]):
            part=text[s['offset'][0]:s['offset'][1]] if 'offset' in s else t['text']
            if query in (t['id'],t.get('section')) or query.casefold() in part.casefold() or query in s['links'] or any(query in es for es in s['links'].values()):
                items.append(dict(id=t['id'],section=t.get('section'),paragraph=t.get('paragraph'),sentence=t.get('sentence'),quote=part,links=s['links']))
    require(items,'No matching claim. Try a shorter quote, section or ID.')
    cs={c for r in items for c in r['links']}
    if query=='verdict':
        cs.update(d['editorial']['claims'])
    es={k for c in cs for k in claims[c]['evidence']}
    result=dict(paper=d['paper'],locations=items,claims=[claims[c] for c in sorted(cs)],
                evidence=[evidence[e] for e in sorted(es)],sources=[sources[k] for k in sorted({evidence[e]['source'] for e in es})])
    if query=='verdict':
        result['editorial']=d['editorial']
    if query=='note':
        result['search']=d['context']['search']
    return result

if __name__=='__main__':
    try:
        print(json.dumps(trace(Path(sys.argv[1]),sys.argv[2]),ensure_ascii=False))
    except (ValueError,OSError,KeyError,IndexError,TypeError) as exc:
        sys.exit(str(exc))
