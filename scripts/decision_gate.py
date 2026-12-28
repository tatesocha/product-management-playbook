#!/usr/bin/env python3
"""Offline consistency check. Never verifies truth or grants authority."""
import argparse
import datetime as dt
import hashlib
import json
import math
import re
import sys
from pathlib import Path

STAGES = ("buyer", "investment", "experiment", "solution", "contract", "pilot",
          "measurement", "adoption", "engineering", "rights")
HEX = re.compile(r"^[a-f0-9]{64}$")
ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:/-]{0,119}$")

def need(ok, reason):
    if not ok:
        raise ValueError(reason)

def keys(obj, wanted, label):
    need(type(obj) is dict and set(obj) == set(wanted.split()), f"{label}: unexpected or missing keys")

def ident(value, label):
    need(type(value) is str and bool(ID.fullmatch(value)), f"{label}: invalid ID")
    return value

def day(value, label):
    need(type(value) is str and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) is not None,
         f"{label}: invalid date")
    return dt.date.fromisoformat(value)

def integer(value, label, minimum=0):
    need(type(value) is int and value >= minimum, f"{label}: invalid integer")

def fraction(value, label):
    need(type(value) in (int, float) and math.isfinite(value) and 0 <= value <= 1,
         f"{label}: expected proportion 0..1")

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
                      allow_nan=False).encode("utf-8")

def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()

def unique_json(pairs):
    obj = {}
    for key, value in pairs:
        need(key not in obj, f"duplicate JSON key: {key}")
        obj[key] = value
    return obj

def assess(record, expected):
    keys(record, "plan plan_sha256 mode reviewer decision_owner decision decision_date checks measurement", "receipt")
    plan = record["plan"]
    keys(plan, "work_id revision metric unit cohort denominator window_start window_end valid_until minimum_n baseline target owner reviewer required_checks exclusions", "plan")
    need(type(expected) is str and HEX.fullmatch(expected), "expected digest: invalid SHA256")
    need(digest(plan) == expected == record["plan_sha256"], "plan digest mismatch")
    for k in ("work_id", "revision", "metric", "cohort", "denominator", "owner", "reviewer"):
        ident(plan[k], k)
    need(plan["unit"] == "proportion", "unsupported unit")
    need(plan["owner"] != plan["reviewer"], "owner and independent reviewer must differ")
    integer(plan["minimum_n"], "minimum_n", 1)
    fraction(plan["baseline"], "baseline")
    fraction(plan["target"], "target")
    need(plan["target"] > plan["baseline"], "target must exceed baseline for this contract")
    start, end, expiry = (day(plan[k], k) for k in ("window_start", "window_end", "valid_until"))
    need(start <= end <= expiry, "window or expiry invalid")
    need(type(plan["exclusions"]) is list, "exclusions must be a list")
    ex = [ident(x, "exclusion") for x in plan["exclusions"]]
    need(len(ex) == len(set(ex)), "duplicate exclusions")
    req = plan["required_checks"]
    need(type(req) is list and len(req) >= len(STAGES), "required checks: missing core stages")
    check_ids, stages = [], []
    for c in req:
        keys(c, "id stage", "required check")
        check_ids.append(ident(c["id"], "required check"))
        stages.append(c["stage"])
    need(set(stages) == set(STAGES) and len(check_ids) == len(set(check_ids)),
         "required checks: missing stage, unknown stage or duplicate ID")
    need(record["mode"] in ("SYNTHETIC", "OBSERVED"), "unknown evidence mode")
    need(record["decision"] in ("AGREE", "HOLD", "STOP"), "unknown decision")
    need(record["decision_owner"] == plan["owner"] and record["reviewer"] == plan["reviewer"],
         "decision owner or reviewer mismatch")
    decision_day = day(record["decision_date"], "decision_date")
    holds = []
    if not end <= decision_day <= expiry:
        holds.append("decision outside frozen review window")
    rows = record["checks"]
    need(type(rows) is list and len(rows) == len(req), "check coverage mismatch")
    observed_ids = []
    for row, expected_row in zip(rows, req):
        keys(row, "id stage status work_id revision plan_sha256 observed_at evidence_id evidence_mode reviewer", "check")
        need(row["id"] == expected_row["id"] and row["stage"] == expected_row["stage"],
             "check IDs/order/stages mismatch")
        need(row["work_id"] == plan["work_id"] and row["revision"] == plan["revision"]
             and row["plan_sha256"] == expected, "check binding mismatch")
        need(row["reviewer"] == plan["reviewer"], "check reviewer mismatch")
        need(row["evidence_mode"] == record["mode"], "mixed synthetic/observed evidence")
        need(row["status"] in ("PASS", "HOLD", "FAIL"), "invalid check status")
        date = day(row["observed_at"], "observed_at")
        if not start <= date <= min(end, decision_day):
            holds.append(row["id"] + ": stale, future, or out-of-window evidence")
        if row["status"] == "PASS" or row["status"] == "FAIL":
            observed_ids.append(ident(row["evidence_id"], "evidence_id"))
        else:
            if row["evidence_id"] is not None:
                observed_ids.append(ident(row["evidence_id"], "evidence_id"))
        if row["status"] != "PASS":
            holds.append(row["id"] + ": " + row["status"])
    need(len(observed_ids) == len(set(observed_ids)), "duplicate evidence references")
    m = record["measurement"]
    keys(m, "work_id revision plan_sha256 cohort denominator window_start window_end eligible accepted reviewed source_id mode", "measurement")
    for k in ("work_id","revision","cohort","denominator","window_start","window_end"):
        need(m[k] == plan[k], "measurement binding mismatch: " + k)
    need(m["plan_sha256"] == expected and m["mode"] == record["mode"], "measurement plan or mode mismatch")
    source = ident(m["source_id"], "measurement source")
    need(source not in observed_ids, "measurement source reused as independent check")
    for k in ("eligible","accepted","reviewed"):
        integer(m[k], k)
    need(m["accepted"] <= m["reviewed"] <= m["eligible"], "accepted/reviewed/eligible counts inconsistent")
    if m["eligible"] < plan["minimum_n"]:
        holds.append("insufficient eligible denominator")
    if m["reviewed"] != m["eligible"]:
        holds.append("incomplete eligible review")
    observed = m["accepted"] / m["eligible"] if m["eligible"] else None
    if observed is None or observed < plan["target"]:
        holds.append("outcome target not established")
    if record["decision"] == "HOLD":
        holds.append("named owner hold")
    if record["decision"] == "STOP":
        # Recommend a reversible stop only with in-window independent contrary proof.
        failing = any(r["status"] == "FAIL" and start <= day(r["observed_at"], "observed_at") <= min(end, decision_day)
                      for r in rows)
        if failing and end <= decision_day <= expiry:
            decision = "STOP"
            holds.append("explicit stop supported by independently recorded failure")
        else:
            decision = "HOLD"
            holds.append("stop decision lacks current contrary proof")
    else:
        decision = "HOLD" if holds else "SHIP"
    return {"recommendation": ("SIMULATED_" if record["mode"] == "SYNTHETIC" else "RECOMMEND_") + decision,
            "plan_sha256": expected, "observed_proportion": observed,
            "eligible": m["eligible"], "accepted": m["accepted"], "reasons": holds,
            "action": "NONE", "boundary": "structural consistency only; no evidence authenticity, model, customer or deployment verification"}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("receipt", type=Path)
    ap.add_argument("--expected-plan-sha256", required=True)
    args = ap.parse_args()
    try:
        data = json.loads(args.receipt.read_text(encoding="utf-8"), object_pairs_hook=unique_json,
                          parse_constant=lambda k: (_ for _ in ()).throw(ValueError("nonfinite JSON: " + k)))
        print(json.dumps(assess(data, args.expected_plan_sha256), sort_keys=True, allow_nan=False))
    except (ValueError, TypeError, KeyError, AttributeError, OverflowError, OSError) as err:
        print(json.dumps({"error": str(err), "recommendation": "HOLD_INVALID", "action": "NONE"}, sort_keys=True))
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
