#!/usr/bin/env python3
from pathlib import Path
import json,sys,tempfile
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'scripts'))
import hardening_core as h
passes=[]; fails=[]
def t(name,cond): (passes if cond else fails).append(name)
# 1 canonical key order
x={'input':{'b':2,'a':1},'evidence':{'evidence_refs':['b','a']},'decision':{},'artifact':{}}
y={'input':{'a':1,'b':2},'evidence':{'evidence_refs':['a','b']},'decision':{},'artifact':{}}
t('deterministic-key-and-evidence-order',h.decision_fingerprints(x)==h.decision_fingerprints(y))
# 2 decision change changes fingerprint
y2=json.loads(json.dumps(y)); y2['decision']={'choice':'B'}
t('decision-change-detected',h.decision_fingerprints(x)['decision_fingerprint']!=h.decision_fingerprints(y2)['decision_fingerprint'])
# 3 locked mutation rejected
base={'brand':{'logo':'A'},'creative':{'angle':'front'}}; cand={'brand':{'logo':'B'},'creative':{'angle':'front'}}
ok,_=h.validate_variation(base,cand,{'locked':['brand.logo'],'controlled':['creative.angle'],'free':[],'forbidden':[],'strict_unclassified_changes':True})
t('locked-field-protected',not ok)
# 4 controlled mutation accepted
cand={'brand':{'logo':'A'},'creative':{'angle':'side'}}; ok,_=h.validate_variation(base,cand,{'locked':['brand.logo'],'controlled':['creative.angle'],'free':[],'forbidden':[],'strict_unclassified_changes':True})
t('controlled-field-change-allowed',ok)
# 5 unclassified mutation rejected
cand={'brand':{'logo':'A'},'creative':{'angle':'front','mood':'new'}}; ok,_=h.validate_variation(base,cand,{'locked':['brand.logo'],'controlled':['creative.angle'],'free':[],'forbidden':[],'strict_unclassified_changes':True})
t('unclassified-change-rejected',not ok)
# 6 current authority beats historical-source
best=h.choose_evidence([{'id':'old','authority_class':'historical','current':False,'verified_at':'2099-01-01'},{'id':'live','authority_class':h.CFG.get('authority_order',['current_first_party'])[0],'current':True,'verified_at':'2026-01-01'}],volatile=True)
t('current-authority-over-historical-source',best and best['id']=='live')
# 7 state projection rejects unknown
sp=h.CFG.get('state_projection',{}); first=next(iter(sp.items())) if sp else None
t('state-projection-known', bool(first and h.validate_state_projection(first[0], first[1][0] if isinstance(first[1],list) else first[1])))
t('state-projection-unknown-rejected', not h.validate_state_projection('__UNKNOWN__','INPUT'))
# 8 downstream-only invalidation
dag={'nodes':{'source':{'depends_on':[]},'derived':{'depends_on':['source']},'other':{'depends_on':[]},'package':{'depends_on':['derived','other']}}}
imp=h.impacted_nodes(dag,['source'])
t('downstream-only-invalidation',imp==['derived','package','source'])
print(f'HARDENING REGRESSION {len(passes)}/{len(passes)+len(fails)} PASS')
for n in passes: print('PASS',n)
for n in fails: print('FAIL',n)
raise SystemExit(1 if fails else 0)
