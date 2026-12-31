"""Check evidence links and review states, never factual truth."""
import argparse
import json
from pathlib import Path
from datetime import date
from validate_article import check

ROOT = Path(__file__).resolve().parents[1]

def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def validate(data, release=False):
    errors = []
    if not isinstance(data, dict):
        return ["Expected an evidence object"]
    statuses = load("config/validation-policy.json")["statuses"]
    ids = set()
    sources = set()
    for kind in ("source", "claim"):
        records = data.get(kind + "s")
        if not isinstance(records, list) or (release and not records):
            errors.append("Expected " + kind + " records")
            continue
        schema = load("schemas/" + kind + ".schema.json")
        for i, item in enumerate(records):
            path = f"{kind}[{i}]"
            issues = check(item, schema, path)
            if issues:
                errors.extend(issues)
                continue
            key = item[kind + "_id"]
            if key in ids:
                errors.append("Duplicate ID " + key)
            if any(isinstance(v, str) and not v.strip() for v in item.values()):
                errors.append(path + " has blank values")
            if kind == "source":
                if item["publication_date"] is not None:
                    try:
                        date.fromisoformat(item["publication_date"])
                    except ValueError:
                        errors.append(path + " invalid date")
            else:
                refs = item["source_ids"]
                status = item["evidence_status"]
                if status not in statuses or (status == "VERIFIED" and not refs):
                    errors.append(path + " invalid status or missing evidence")
                if set(refs) - sources or len(set(refs)) != len(refs):
                    errors.append(path + " unknown or repeated source")
                if release and (status != "VERIFIED" or item["review_required"]):
                    errors.append(path + " unresolved")
            ids.add(key)
        if kind == "source":
            sources = ids.copy()
    return errors

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--release", action="store_true")
    args = parser.parse_args()
    try:
        errors = validate(json.loads(args.ledger.read_text(encoding="utf-8")), args.release)
    except (OSError, ValueError) as exc:
        errors = [str(exc)]
    print("\n".join(errors) if errors else "Evidence structure passed")
    raise SystemExit(bool(errors))
