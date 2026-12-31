#!/usr/bin/env python3
"""Sequential event-loop controller shared by this skill.

Overlay model: domain-specific workflow state remains authoritative for domain gates;
this controller records the cross-cutting operational loop:
INPUT -> EVIDENCE -> PLANNED -> EXECUTING -> VALIDATING -> ... -> DELIVERED -> ITERATING.
"""
from __future__ import annotations
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, json, sys, uuid

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "event-loop.json"

def now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)

def sha(obj):
    return hashlib.sha256(canonical(obj).encode("utf-8")).hexdigest()

def load_config():
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))

def loop_dir(project: Path): return project / ".loop"
def state_path(project: Path): return loop_dir(project) / "state.json"
def ledger_path(project: Path): return loop_dir(project) / "event-ledger.jsonl"
def correction_path(project: Path): return loop_dir(project) / "correction-queue.json"
def delivery_path(project: Path): return loop_dir(project) / "delivery-gate.json"

def read_json(path, default):
    if not path.exists(): return default
    return json.loads(path.read_text(encoding="utf-8"))

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def init_project(project: Path, project_id: str = ""):
    cfg=load_config(); ld=loop_dir(project); ld.mkdir(parents=True, exist_ok=True)
    if state_path(project).exists(): return read_json(state_path(project), {})
    pid=project_id or project.name or "project"
    state={
        "schema_version":1,"loop_version":cfg["loop_version"],"project_id":pid,
        "loop_state":"INPUT","sequence":0,"last_event_hash":"GENESIS","updated_at":now(),
        "last_validation":{"status":"NOT_RUN","sequence":None,"at":None},
        "delivery":{"status":"PENDING","validated_at":None},
    }
    write_json(state_path(project), state)
    write_json(correction_path(project), {"schema_version":1,"corrections":[]})
    write_json(delivery_path(project), {"schema_version":1,"status":"PENDING","checks":{},"validated_at":None})
    ledger_path(project).touch()
    append_event(project,"LOOP_INITIALIZED","INPUT","INPUT","PASS",[],"Sequential loop initialized","system")
    return read_json(state_path(project), {})

def require(project: Path):
    if not state_path(project).exists(): init_project(project)
    return read_json(state_path(project), {})

def append_event(project, event_type, before, after, status="PASS", evidence=None, note="", actor="agent", extra=None):
    state=read_json(state_path(project), {})
    seq=int(state.get("sequence",0))+1
    event={
        "schema_version":1,"event_id":f"evt-{seq:06d}-{uuid.uuid4().hex[:8]}","sequence":seq,
        "timestamp":now(),"project_id":state.get("project_id", project.name),"event_type":event_type,
        "state_before":before,"state_after":after,"status":status,"actor":actor,
        "evidence_refs":evidence or [],"note":note,"prev_hash":state.get("last_event_hash","GENESIS")
    }
    if extra: event["data"]=extra
    event["event_hash"]=sha(event)
    with ledger_path(project).open("a",encoding="utf-8") as f: f.write(json.dumps(event,ensure_ascii=False)+"\n")
    state["sequence"]=seq; state["last_event_hash"]=event["event_hash"]; state["loop_state"]=after; state["updated_at"]=event["timestamp"]
    write_json(state_path(project), state)
    return event

def transition(project: Path, to_state: str, event_type="STATE_TRANSITION", evidence=None, note="", actor="agent"):
    cfg=load_config(); state=require(project); cur=state["loop_state"]
    if to_state not in cfg["transitions"].get(cur,[]):
        raise ValueError(f"Illegal loop transition: {cur} -> {to_state}")
    if to_state=="DELIVERY_VALIDATING" and state.get("last_validation",{}).get("status")!="PASS":
        raise ValueError("DELIVERY_VALIDATING requires the latest validation to PASS")
    event=append_event(project,event_type,cur,to_state,"PASS",evidence,note,actor)
    if to_state in ("EXECUTING","ITERATING","CORRECTING"):
        state=read_json(state_path(project),{})
        state["last_validation"]={"status":"NOT_RUN","sequence":None,"at":None}
        state["delivery"]={"status":"PENDING","validated_at":None}
        write_json(state_path(project),state)
    return event

def validation_result(project: Path, passed: bool, evidence=None, note="", actor="agent"):
    state=require(project); cur=state["loop_state"]
    if cur not in ("VALIDATING","REVALIDATING"):
        raise ValueError("Validation results may only be recorded in VALIDATING or REVALIDATING.")
    status="PASS" if passed else "FAIL"
    event=append_event(project,"VALIDATION_RESULT",cur,cur,status,evidence,note,actor)
    state=read_json(state_path(project),{})
    state["last_validation"]={"status":status,"sequence":event["sequence"],"at":event["timestamp"]}
    write_json(state_path(project),state)
    return event

def corrections(project):
    return read_json(correction_path(project), {"schema_version":1,"corrections":[]})

def add_correction(project: Path, correction_id: str, severity: str, description: str, source_event_id="", note=""):
    q=corrections(project)
    if any(x.get("id")==correction_id for x in q["corrections"]): raise ValueError("Duplicate correction id")
    item={"id":correction_id,"severity":severity.upper(),"description":description,"source_event_id":source_event_id,
          "status":"OPEN","opened_at":now(),"resolved_at":None,"revalidated_at":None,"note":note}
    q["corrections"].append(item); write_json(correction_path(project),q)
    state=require(project); cur=state["loop_state"]
    if cur in ("VALIDATING","REVALIDATING","DELIVERY_VALIDATING"):
        transition(project,"CORRECTING","CORRECTION_OPENED",[],f"{correction_id}: {description}")
    else:
        append_event(project,"CORRECTION_OPENED",cur,cur,"FAIL",[],f"{correction_id}: {description}",extra={"severity":severity})
    return item

def resolve_correction(project: Path, correction_id: str, evidence=None, note=""):
    state=require(project)
    if state["loop_state"]!="CORRECTING": raise ValueError("Resolution must occur while CORRECTING")
    q=corrections(project); found=None
    for x in q["corrections"]:
        if x.get("id")==correction_id:
            if x.get("status")=="CLOSED": raise ValueError("Correction already closed")
            x["status"]="RESOLVED_PENDING_REVALIDATION"; x["resolved_at"]=now(); x["resolution_evidence"]=evidence or []; x["note"]=note or x.get("note",""); found=x
    if not found: raise ValueError("Unknown correction id")
    write_json(correction_path(project),q)
    state=require(project)
    if state["loop_state"]!="CORRECTING": raise ValueError("Resolution must occur while CORRECTING")
    transition(project,"REVALIDATING","CORRECTION_RESOLVED",evidence,f"{correction_id}: resolution submitted")
    return found

def close_revalidated(project: Path, correction_id: str, evidence=None, note=""):
    state=require(project)
    if state["loop_state"]!="REVALIDATING": raise ValueError("Correction revalidation must occur in REVALIDATING")
    q=corrections(project)
    item=next((x for x in q["corrections"] if x.get("id")==correction_id),None)
    if not item or item.get("status")!="RESOLVED_PENDING_REVALIDATION": raise ValueError("Correction is not awaiting revalidation")
    ev=validation_result(project,True,evidence,note or f"Revalidated {correction_id}")
    q=corrections(project); found=None
    for x in q["corrections"]:
        if x.get("id")==correction_id:
            if x.get("status")!="RESOLVED_PENDING_REVALIDATION": raise ValueError("Correction is not awaiting revalidation")
            x["status"]="CLOSED"; x["revalidated_at"]=now(); x["revalidation_event_id"]=ev["event_id"]; found=x
    if not found: raise ValueError("Unknown correction id")
    write_json(correction_path(project),q)
    return found

def blocking_open(project: Path):
    cfg=load_config(); blocking=set(cfg.get("blocking_severities",[])); q=corrections(project)
    return [x for x in q["corrections"] if x.get("severity") in blocking and x.get("status")!="CLOSED"]


def delivery_gate(project: Path, evidence=None, note=""):
    cfg=load_config(); state=require(project)
    if state["loop_state"]!=cfg["delivery_validation_state"]: raise ValueError("Delivery gate requires DELIVERY_VALIDATING")
    blockers=blocking_open(project); lv=state.get("last_validation",{})
    checks={
        "ledger_integrity": validate_ledger(project)[0],
        "no_blocking_corrections": not blockers,
        "latest_validation_pass": lv.get("status")=="PASS",
    }
    passed=all(checks.values())
    write_json(delivery_path(project),{"schema_version":1,"status":"PASS" if passed else "FAIL","checks":checks,"validated_at":now(),"note":note})
    append_event(project,"DELIVERY_GATE",state["loop_state"],state["loop_state"],"PASS" if passed else "FAIL",evidence,note,extra=checks)
    if not passed: raise ValueError("Delivery gate failed: "+", ".join(k for k,v in checks.items() if not v))
    transition(project,cfg["delivered_state"],"DELIVERY_COMMITTED",evidence,note)
    state=read_json(state_path(project),{}); state["delivery"]={"status":"PASS","validated_at":now()}; write_json(state_path(project),state)
    return checks

def validate_ledger(project: Path):
    if not ledger_path(project).exists(): return False,["Missing event ledger"]
    prev="GENESIS"; seq=0; errors=[]
    for raw in ledger_path(project).read_text(encoding="utf-8").splitlines():
        if not raw.strip(): continue
        try: ev=json.loads(raw)
        except Exception as e: errors.append(f"Invalid JSONL event: {e}"); continue
        seq+=1
        if ev.get("sequence")!=seq: errors.append(f"Sequence mismatch at {seq}")
        if ev.get("prev_hash")!=prev: errors.append(f"Hash-chain predecessor mismatch at {seq}")
        got=ev.get("event_hash"); clone=dict(ev); clone.pop("event_hash",None); expected=sha(clone)
        if got!=expected: errors.append(f"Event hash mismatch at {seq}")
        prev=got
    state=read_json(state_path(project),{})
    if state.get("sequence")!=seq: errors.append("State sequence does not match ledger")
    if seq and state.get("last_event_hash")!=prev: errors.append("State last_event_hash does not match ledger")
    return not errors,errors

def validate_project_loop(project: Path):
    errors=[]; ok,le=validate_ledger(project); errors.extend(le)
    state=require(project); q=corrections(project)
    ids=[x.get("id") for x in q.get("corrections",[])];
    if len(ids)!=len(set(ids)): errors.append("Duplicate correction ids")
    if state.get("delivery",{}).get("status")=="PASS" and blocking_open(project): errors.append("Delivered project has unresolved blocking corrections")
    return not errors,errors

def cli():
    ap=argparse.ArgumentParser(); ap.add_argument("project")
    sub=ap.add_subparsers(dest="cmd",required=True)
    s=sub.add_parser("init"); s.add_argument("--project-id",default="")
    s=sub.add_parser("transition"); s.add_argument("--to",required=True); s.add_argument("--event",default="STATE_TRANSITION"); s.add_argument("--evidence",action="append",default=[]); s.add_argument("--note",default="")
    s=sub.add_parser("validate-result"); s.add_argument("--pass",dest="passed",action="store_true"); s.add_argument("--fail",dest="failed",action="store_true"); s.add_argument("--evidence",action="append",default=[]); s.add_argument("--note",default="")
    s=sub.add_parser("add-correction"); s.add_argument("--id",required=True); s.add_argument("--severity",required=True); s.add_argument("--description",required=True); s.add_argument("--source-event-id",default=""); s.add_argument("--note",default="")
    s=sub.add_parser("resolve-correction"); s.add_argument("--id",required=True); s.add_argument("--evidence",action="append",default=[]); s.add_argument("--note",default="")
    s=sub.add_parser("close-revalidated"); s.add_argument("--id",required=True); s.add_argument("--evidence",action="append",default=[]); s.add_argument("--note",default="")
    s=sub.add_parser("delivery-gate"); s.add_argument("--evidence",action="append",default=[]); s.add_argument("--note",default="")
    sub.add_parser("validate")
    a=ap.parse_args(); project=Path(a.project)
    try:
        if a.cmd=="init": out=init_project(project,a.project_id)
        elif a.cmd=="transition": out=transition(project,a.to,a.event,a.evidence,a.note)
        elif a.cmd=="validate-result":
            if a.passed==a.failed: raise ValueError("Choose exactly one of --pass or --fail")
            out=validation_result(project,a.passed,a.evidence,a.note)
        elif a.cmd=="add-correction": out=add_correction(project,a.id,a.severity,a.description,a.source_event_id,a.note)
        elif a.cmd=="resolve-correction": out=resolve_correction(project,a.id,a.evidence,a.note)
        elif a.cmd=="close-revalidated": out=close_revalidated(project,a.id,a.evidence,a.note)
        elif a.cmd=="delivery-gate": out=delivery_gate(project,a.evidence,a.note)
        elif a.cmd=="validate":
            ok,errors=validate_project_loop(project); out={"status":"PASS" if ok else "FAIL","errors":errors};
            print(json.dumps(out,indent=2)); return 0 if ok else 1
        print(json.dumps(out,indent=2,ensure_ascii=False)); return 0
    except Exception as e:
        print(f"ERROR: {e}",file=sys.stderr); return 1
if __name__=="__main__": raise SystemExit(cli())
