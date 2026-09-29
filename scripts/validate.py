#!/usr/bin/env python3
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

skills = json.loads((DATA/"skills.json").read_text())
rules = json.loads((DATA/"unlock_rules.json").read_text())
rels = json.loads((DATA/"relations.json").read_text())
bench = json.loads((DATA/"benchmarks.json").read_text())

errors = []
ids = [x["id"] for x in skills]
skill_ids = set(ids)

if len(ids) != len(skill_ids):
    errors.append("duplicate skill id")

def walk(rule, where):
    if not isinstance(rule, dict):
        errors.append(f"{where}: rule not object"); return
    if rule.get("type") == "skill_mastered":
        sid = rule.get("skill_id")
        if sid not in skill_ids:
            errors.append(f"{where}: missing skill ref {sid}")
        return
    if rule.get("op") in {"and","or"}:
        rs = rule.get("rules")
        if not isinstance(rs, list) or not rs:
            errors.append(f"{where}: empty boolean rule")
        else:
            for i,r in enumerate(rs):
                walk(r, f"{where}.{i}")
        return
    errors.append(f"{where}: unknown rule form {rule}")

for row in rules:
    if row["skill_id"] not in skill_ids:
        errors.append(f"unlock target missing: {row['skill_id']}")
    walk(row["rule"], f"unlock:{row['skill_id']}")

for r in rels:
    for k in ("from","to"):
        if r[k] not in skill_ids:
            errors.append(f"relation {k} missing: {r[k]}")

bench_ids = {x["skill_id"] for x in bench}
missing_bench = skill_ids - bench_ids
extra_bench = bench_ids - skill_ids
if missing_bench:
    errors.append(f"missing benchmarks: {sorted(missing_bench)}")
if extra_bench:
    errors.append(f"extra benchmarks: {sorted(extra_bench)}")

if errors:
    print("\n".join("ERROR: "+x for x in errors))
    sys.exit(1)

domains = {}
for s in skills:
    domains[s["domain"]] = domains.get(s["domain"],0)+1

print(f"OK: {len(skills)} skills, {len(rules)} unlock rules, {len(rels)} relations")
print("domains:", json.dumps(domains, ensure_ascii=False, sort_keys=True))
