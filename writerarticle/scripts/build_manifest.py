"""Refresh the release inventory during explicitly requested skill maintenance."""
from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[1]
def build(root=ROOT):
    root=Path(root)
    text=(root/'SKILL.md').read_text(encoding='utf-8')
    version=re.search(r'^  version: ["\']?([^"\'\n]+)',text,re.M).group(1)
    items=[]
    for p in sorted(root.rglob('*')):
        if not p.is_file() or p.name=='DISTRIBUTION.json' or '__pycache__' in p.parts or p.suffix=='.pyc':continue
        b=p.read_bytes();items.append({'path':p.relative_to(root).as_posix(),'size_bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
    result={'schema_version':1,'skill':root.name,'version':version,'file_count':len(items),'files':items}
    (root/'DISTRIBUTION.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
    return result
if __name__=='__main__':print(json.dumps({'file_count':build()['file_count']}))
