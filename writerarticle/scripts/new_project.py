#!/usr/bin/env python3
from pathlib import Path
from datetime import datetime, timezone
import argparse,json,re,shutil
from event_loop import init_project
ROOT=Path(__file__).resolve().parents[1]
def now(): return datetime.now(timezone.utc).replace(microsecond=0).isoformat()
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('destination'); ap.add_argument('--name',default='WRITERARTICLE Project'); a=ap.parse_args(); dest=Path(a.destination)
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        ap.error('Destination is not empty. Resume with validate_project.py --advanced or choose a fresh directory.')
    dest.mkdir(parents=True,exist_ok=True)
    for d in ['BRIEF','RESEARCH','ARCHITECTURE','DRAFTS','VISUALS','QA','DELIVERY']: (dest/d).mkdir(exist_ok=True)
    st=json.loads((ROOT/'templates/project-state.json').read_text(encoding='utf-8')); st['project_id']=re.sub(r'[^a-z0-9]+','-',a.name.lower()).strip('-') or 'blog-project'; st['updated_at']=now(); (dest/'PROJECT-STATE.json').write_text(json.dumps(st,indent=2)+'\n')
    shutil.copy2(ROOT/'templates/source-ledger.md',dest/'SOURCES.md')
    init_project(dest,st['project_id']); print(dest)
if __name__=='__main__': main()
