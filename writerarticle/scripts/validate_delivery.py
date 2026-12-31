"""Resolve the same approved paths for validation and export."""
import argparse
import json
from pathlib import Path
from delivery_state import state_errors
from validate_article import check
from validate_evidence import validate as validate_evidence

ROOT = Path(__file__).resolve().parents[1]
POLICY = json.loads((ROOT / "config/validation-policy.json").read_text(encoding="utf-8"))
FORMATS = set(POLICY["formats"])
IMAGES = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"}
SCHEMA = json.loads((ROOT / "schemas/delivery.schema.json").read_text(encoding="utf-8"))

def safe_child(base, name):
    rel = Path(name)
    if rel.anchor or any(x.startswith(".") or ":" in x for x in rel.parts):
        raise ValueError(f"Invalid relative path {name}")
    p = base
    for part in rel.parts:
        p /= part
        if p.is_symlink() or getattr(p, "is_junction", lambda: False)():
            raise ValueError(f"Linked path {p}")
    if not p.resolve().is_relative_to(base.resolve()):
        raise ValueError(f"Outside delivery folder {p}")
    return p

def fmt(p):
    return "images" if p.suffix.lower() in IMAGES else p.suffix.lower()[1:]

def article(p):
    stem = p.stem.lower().replace("_", "-").replace(" ", "-")
    return fmt(p) in FORMATS - {"images"} and stem not in POLICY["reserved_stems"]

def nonempty(p):
    if not p.is_file() or not p.stat().st_size:
        return False
    return fmt(p) not in {"md","html"} or bool(p.read_text(encoding="utf-8-sig").strip())

def resolve_group(folder, required, full):
    manifest = safe_child(folder, "DELIVERY.json")
    selected = set()
    if manifest.exists():
        data = json.loads(manifest.read_text(encoding="utf-8-sig"))
        errors = check(data, SCHEMA)
        if errors:
            raise ValueError("; ".join(errors))
        canonical = safe_child(folder, data["canonical_source"])
        if not article(canonical) or not nonempty(canonical):
            raise ValueError("Invalid canonical article")
        approved = [safe_child(folder, x) for x in data["delivery_files"]]
        if len(set(approved)) != len(approved) or any(not nonempty(p) for p in approved):
            raise ValueError("Duplicate, missing or empty approved file")
        if fmt(canonical) in required and canonical not in approved:
            raise ValueError("Canonical output missing from approval list")
        if full:
            selected.update(approved)
        else:
            for kind in required:
                matches = [p for p in approved if fmt(p) == kind and (article(p) or kind == "images")]
                if kind == fmt(canonical):
                    matches = [canonical]
                if kind != "images" and len(matches) > 1:
                    raise ValueError(f"Ambiguous approved outputs for {kind}")
                selected.update(matches)
    else:
        if full:
            raise ValueError("Full delivery requires an approved DELIVERY.json")
        for kind in required:
            if kind == "images":
                images = safe_child(folder, "IMAGES")
                paths = [p for p in images.glob("*") if fmt(p) == kind]
            else:
                paths = [p for p in folder.iterdir() if fmt(p) == kind and article(p)]
                if len(paths) > 1:
                    raise ValueError(f"Ambiguous {kind} output. Supply DELIVERY.json")
            for p in paths:
                selected.add(safe_child(folder, p.relative_to(folder)))
    if any(not nonempty(p) for p in selected):
        raise ValueError("Empty or missing output")
    found = {fmt(p) for p in selected if article(p) or fmt(p) == "images"}
    if set(required) - found:
        raise ValueError(f"Missing requested output {sorted(set(required) - found)}")
    return selected

def release_errors(folder, advanced=False):
    errors = state_errors(folder, advanced)
    try:
        ledger = safe_child(folder, "EVIDENCE.json")
        if ledger.exists():
            data = json.loads(ledger.read_text(encoding="utf-8-sig"))
            errors.extend(f"{ledger}: {issue}" for issue in validate_evidence(data, release=True))
    except (OSError, ValueError, RuntimeError) as exc:
        errors.append(str(exc))
    return errors

def select_files(root, required=(), articles=(), advanced=False, full=False):
    root = Path(root).resolve()
    if not root.is_dir() or not required or set(required) - FORMATS:
        return set(), ["Specify a project directory and supported formats"]
    selected, errors = set(), release_errors(root, advanced)
    names = articles or [p.name for p in root.iterdir() if p.is_dir() and p.name[:2].isdigit()] or ["."]
    for name in names:
        try:
            folder = safe_child(root, name)
            if not folder.is_dir():
                raise ValueError("Missing directory")
            if folder != root:
                errors.extend(release_errors(folder))
            selected.update(resolve_group(folder, required, full))
        except (ValueError, OSError, RuntimeError) as exc:
            errors.append(f"{name} — {exc}")
    return selected, errors

def validate(root, required=(), articles=(), advanced=False, full=False):
    return select_files(root, required, articles, advanced, full)[1]

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("project")
    parser.add_argument("--require", nargs="+", choices=sorted(FORMATS), required=True)
    parser.add_argument("--article", action="append", default=[])
    parser.add_argument("--advanced", action="store_true")
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    files, errors = select_files(args.project, args.require, args.article, args.advanced, args.full)
    print("Delivery structure failed" if errors else "Delivery structure passed")
    print("\n".join(errors or sorted(map(str, files))))
    raise SystemExit(bool(errors))
