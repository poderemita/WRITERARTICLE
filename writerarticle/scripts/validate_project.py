#!/usr/bin/env python3
from pathlib import Path
import argparse,json,sys
from event_loop import validate_project_loop
ap=argparse.ArgumentParser(); ap.add_argument('project'); ap.add_argument('--advanced',action='store_true'); a=ap.parse_args(); root=Path(a.project); errors=[]; warnings=[]
if not root.is_dir(): raise SystemExit('Project directory not found')
sp=root/'PROJECT-STATE.json'
if not sp.exists():
    if a.advanced: errors.append('Missing PROJECT-STATE.json')
else:
    try: st=json.loads(sp.read_text(encoding='utf-8'))
    except Exception as e: errors.append('Invalid PROJECT-STATE.json: '+str(e)); st={}
    if st.get('workflow_state') not in {'PLANNED','RESEARCHED','ARCHITECTED','DRAFTED','QA','FINAL','PUBLISHED'}: warnings.append('Unknown workflow_state')
if not (root/'SOURCES.md').exists(): warnings.append('Missing SOURCES.md')
if not (root/'.loop').exists():
    if a.advanced: errors.append('Missing sequential .loop project state')
else:
    ok,errs=validate_project_loop(root)
    if not ok: errors.extend('Event loop: '+e for e in errs)
print('PROJECT VALIDATION', 'PASSED' if not errors else 'FAILED')
for x in errors: print('ERROR:',x)
for x in warnings: print('WARN:',x)
raise SystemExit(1 if errors else 0)
