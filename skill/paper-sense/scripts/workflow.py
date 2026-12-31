"""Validate in memory, review once, then publish one immutable pair."""
import argparse
import contextlib
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
from build import build
from validate import require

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

def process(mode,path,run,patch=None):
    require(run.is_dir() or not run.exists(),'Expected a folder')
    require(not run.is_symlink(),'Choose a real directory')
    final=run/'final'
    require(not final.exists() and not final.is_symlink(),'Published. Use a fresh run ID.')
    work=run/'working'
    require(not work.is_symlink(),'Invalid working path')
    data=read(path)
    if patch:
        update(data,read(patch))
    require('{' in data['headline'],'Add claim marker to headline')
    digest=hashlib.sha256(json.dumps(data,ensure_ascii=False).encode()).hexdigest()
    work.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        folder=Path(tmp)
        draft=folder/'draft.json'
        draft.write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
        pair=folder/'pair'
        report=io.StringIO()
        with contextlib.redirect_stdout(report):
            build(draft,pair)
        print(report.getvalue().splitlines()[0])
        if 'Advisory' in report.getvalue():
            print('Review density once. No edits for counts alone.')
        record=read(pair/'evidence.json')
        require(record['decisions'][0].get('section')=='headline','Unmapped headline')
        if mode=='publish':
            require((work/'review.sha256').exists(),'Preview before publishing')
            require((work/'review.sha256').read_text()==hashlib.sha256(json.dumps(read(path),ensure_ascii=False).encode()).hexdigest(),'Preview the base draft first')
        draft.replace(work/'draft.json')
        (folder/'hash').write_text(digest)
        (folder/'hash').replace(work/'review.sha256')
        if mode=='preview':
            (pair/'research-brief.md').replace(work/'preview.md')
            print((work/'preview.md').read_text(encoding='utf8'))
        else:
            pair.rename(final)
            print('Validated and published',final,len(record['assessments']),'claims',len(record['decisions']),'locations')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['preview','publish'])
    parser.add_argument('draft',type=Path)
    parser.add_argument('run',type=Path)
    parser.add_argument('--patch',type=Path)
    a=parser.parse_args()
    try:
        process(a.mode,a.draft,a.run,a.patch)
    except (ValueError,KeyError,TypeError,IndexError,AttributeError,OSError) as exc:
        sys.exit(f'Fix only the indicated draft field: {exc}')
