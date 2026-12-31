"""Exercise actual project transitions and recovery; no learning store."""
from pathlib import Path
import tempfile,json
import event_loop as el
def rejected(fn):
    try:fn()
    except (ValueError,KeyError):return
    raise AssertionError('Expected rejection')
def advance(p):
    el.init_project(p,'fixture')
    for state in ['EVIDENCE','PLANNED','EXECUTING','VALIDATING']:el.transition(p,state)
def main():
    count=0
    with tempfile.TemporaryDirectory() as td:
        base=Path(td);p=base/'illegal';el.init_project(p);rejected(lambda:el.transition(p,'EXECUTING'));count+=1
        p=base/'failed';advance(p);el.validation_result(p,False);rejected(lambda:el.transition(p,'DELIVERY_VALIDATING'));count+=1
        p=base/'corrected';advance(p);el.validation_result(p,False);el.add_correction(p,'C1','P1','fixture');el.resolve_correction(p,'C1',['fix']);el.close_revalidated(p,'C1',['qa']);el.transition(p,'DELIVERY_VALIDATING');el.delivery_gate(p);assert el.validate_project_loop(p)[0];count+=1
        assert not any('memory' in x.name for x in (p/'.loop').iterdir());assert not hasattr(el,'commit_memory');count+=1
        el.transition(p,'ITERATING');assert el.require(p)['last_validation']['status']=='NOT_RUN';count+=1
        p=base/'blocked';advance(p);el.validation_result(p,True);el.transition(p,'DELIVERY_VALIDATING');el.add_correction(p,'B1','P1','late blocker');rejected(lambda:el.transition(p,'DELIVERY_VALIDATING'));count+=1
        p=base/'tamper';advance(p);path=p/'.loop/event-ledger.jsonl';lines=path.read_text().splitlines();item=json.loads(lines[-1]);item['note']='tampered';lines[-1]=json.dumps(item);path.write_text('\n'.join(lines)+'\n');assert not el.validate_ledger(p)[0];count+=1
        p=base/'invalid-correction';advance(p);el.add_correction(p,'C1','P1','fixture');before=(p/'.loop/state.json').read_bytes();rejected(lambda:el.close_revalidated(p,'unknown'));assert before==(p/'.loop/state.json').read_bytes();count+=1
    print(f'EVENT LOOP REGRESSION: {count}/{count} passed');return 0
if __name__=='__main__':raise SystemExit(main())
