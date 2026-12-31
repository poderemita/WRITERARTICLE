#!/usr/bin/env python3
from pathlib import Path
import subprocess,sys,tempfile
root=Path(__file__).resolve().parents[1]; errors=[]
for script in ['run_event_loop_regression.py','validate_skill.py']:
    if subprocess.run([sys.executable,str(root/'scripts'/script)]).returncode: errors.append(script+' failed')
with tempfile.TemporaryDirectory() as td:
    p=Path(td)/'project'
    if subprocess.run([sys.executable,str(root/'scripts/new_project.py'),str(p),'--name','Regression Editorial']).returncode: errors.append('new_project failed')
    if subprocess.run([sys.executable,str(root/'scripts/validate_project.py'),str(p)]).returncode: errors.append('validate_project failed')
if subprocess.run([sys.executable,'-m','unittest','discover','-s',str(root/'tests')]).returncode:
    errors.append('Unit tests failed')
print('REGRESSION SUITE', 'PASSED' if not errors else 'FAILED')
for e in errors: print('ERROR:',e)
raise SystemExit(1 if errors else 0)
