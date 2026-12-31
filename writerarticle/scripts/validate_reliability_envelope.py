#!/usr/bin/env python3
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[1]
CFG=ROOT/'config'/'reliability-envelope.json'
DEP=ROOT/'config'/'dependency-contract.json'
ROUTING=ROOT/'config'/'context-routing.json'
SCHEMA=ROOT/'schemas'/'reliability-envelope.schema.json'
errors=[]
for p in [CFG,DEP,ROUTING,SCHEMA]:
    if not p.exists(): errors.append(f'missing {p.relative_to(ROOT)}')
try:
    cfg=json.loads(CFG.read_text(encoding='utf-8'))
except Exception as e:
    cfg={}; errors.append(f'invalid reliability config: {e}')
try:
    dep=json.loads(DEP.read_text(encoding='utf-8'))
except Exception as e:
    dep={}; errors.append(f'invalid dependency contract: {e}')
required=['project_intent_maturity','context_efficiency','authority_quality','structural_reliability','seml','msh','testability','delivery_integrity']
for k in required:
    if k not in cfg.get('dimensions',{}): errors.append(f'missing dimension {k}')
for k in ['runtime_generated','external','informational','optional','informational_source_patterns','ignore_edges']:
    if k not in dep or not isinstance(dep.get(k),list): errors.append(f'dependency contract missing list {k}')
pim=cfg.get('dimensions',{}).get('project_intent_maturity',{})
if len(pim.get('required_fields',[]))<8: errors.append('PIM required_fields incomplete')
aq=cfg.get('dimensions',{}).get('authority_quality',{})
if aq.get('raw_source_count_affects_score') is not False: errors.append('raw source count must not raise authority quality')
if not cfg.get('non_compensatory_gates',False): errors.append('non-compensatory gates must be enabled')
try:
    routing=json.loads(ROUTING.read_text(encoding='utf-8'))
except Exception as e:
    routing={}; errors.append(f'invalid context routing: {e}')
for k in ['always_active','on_demand','historical','excluded']:
    if k not in routing or not isinstance(routing.get(k),list): errors.append(f'context routing missing list {k}')
if errors:
    print('RELIABILITY ENVELOPE VALIDATION FAIL')
    for e in errors: print('-',e)
    sys.exit(1)
print('RELIABILITY ENVELOPE VALIDATION PASS')
print('domain=',cfg.get('domain'))
print('dimensions=',len(cfg.get('dimensions',{})))
