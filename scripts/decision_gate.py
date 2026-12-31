#!/usr/bin/env python3
"""Offline consistency check. Never verifies truth or grants authority."""
import argparse
import datetime as dt
import hashlib
import json
import math
import re
import sys
from fractions import Fraction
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

def boolean(value, label):
    need(type(value) is bool, f"{label}: expected boolean")

QUALITY = {"calibration", "reliability", "economics", "comprehension"}

def unique_ids(values, label):
    need(type(values) is list and bool(values), f"{label}: expected nonempty list")
    ids = [ident(x, label) for x in values]
    need(len(ids) == len(set(ids)), f"{label}: duplicates")
    return set(ids)

def quality_assess(plan, record, expected, start, end, decision_day, source_ids):
    """Opt-in quality proof; legacy receipts remain byte-compatible."""
    contract = plan["quality_contract"]
    evidence = record["quality_evidence"]
    need(type(contract) is dict and bool(contract) and set(contract) <= QUALITY,
         "quality contract: unknown or empty requirements")
    need(type(evidence) is dict and set(evidence) == set(contract), "quality evidence coverage mismatch")
    holds, metrics = [], {}
    for key, requirement in contract.items():
        q = evidence[key]
        keys(q, "work_id revision plan_sha256 mode reviewer observed_at source_id data", key)
        for k in ("work_id", "revision", "reviewer"):
            need(q[k] == plan[k], f"{key}: {k} mismatch")
        need(q["plan_sha256"] == expected and q["mode"] == record["mode"],
             f"{key}: plan digest or mode mismatch")
        source = ident(q["source_id"], key + " source")
        need(source not in source_ids, "quality evidence source reused")
        source_ids.add(source)
        if not start <= day(q["observed_at"], key + " date") <= min(end, decision_day):
            holds.append(key + ": evidence out of window")
        data = q["data"]
        if key == "calibration":
            keys(requirement, "minimum_per_class minimum_critical_holdout max_false_accept max_false_reject", key)
            integer(requirement["minimum_per_class"], "minimum_per_class", 1)
            integer(requirement["minimum_critical_holdout"], "minimum_critical_holdout", 1)
            for k in ("max_false_accept", "max_false_reject"):
                fraction(requirement[k], k)
            need(type(data) is list, "calibration data must be list")
            ids, counts = set(), {(split, truth): 0 for split in ("CALIBRATION", "HOLDOUT") for truth in (True, False)}
            fa = fr = critical = critical_n = 0
            for row in data:
                keys(row, "case_id split human_accept judge_accept critical_failure", "calibration row")
                i = ident(row["case_id"], "calibration case")
                need(i not in ids, "calibration case reused across split or duplicated")
                ids.add(i)
                need(row["split"] in ("CALIBRATION", "HOLDOUT"), "invalid calibration split")
                for f in ("human_accept", "judge_accept", "critical_failure"):
                    boolean(row[f], f)
                need(not (row["critical_failure"] and row["human_accept"]), "critical failure cannot be human-accepted as valid")
                counts[(row["split"], row["human_accept"])] += 1
                if row["split"] == "HOLDOUT":
                    fa += int(not row["human_accept"] and row["judge_accept"])
                    fr += int(row["human_accept"] and not row["judge_accept"])
                    critical_n += int(row["critical_failure"])
                    critical += int(row["critical_failure"] and row["judge_accept"])
            nneg, npos = counts[("HOLDOUT", False)], counts[("HOLDOUT", True)]
            far, frr = fa / nneg if nneg else None, fr / npos if npos else None
            if min(counts.values()) < requirement["minimum_per_class"] or critical_n < requirement["minimum_critical_holdout"]:
                holds.append(key + ": insufficient independent class coverage")
            if far is None or far > requirement["max_false_accept"] or frr is None or frr > requirement["max_false_reject"] or critical:
                holds.append(key + ": judge error guardrail not established")
            metrics[key] = {"holdout_false_accept": fa, "holdout_negative": nneg,
                            "holdout_false_reject": fr, "holdout_positive": npos,
                            "critical_false_accept": critical, "critical_holdout": critical_n,
                            "false_accept_rate": far, "false_reject_rate": frr}
        elif key == "reliability":
            keys(requirement, "case_ids k minimum_mean minimum_all_k", key)
            ids = unique_ids(requirement["case_ids"], "reliability cases")
            integer(requirement["k"], "k", 2)
            for k in ("minimum_mean", "minimum_all_k"):
                fraction(requirement[k], k)
            need(type(data) is list, "reliability must be list")
            seen, totals, passes = set(), {i:0 for i in ids}, {i:0 for i in ids}
            for row in data:
                keys(row, "case_id trial status", "trial")
                i = ident(row["case_id"], "trial case"); integer(row["trial"], "trial index", 1)
                need(i in ids and row["trial"] <= requirement["k"] and (i,row["trial"]) not in seen,
                     "unexpected or duplicate trial")
                need(row["status"] in ("PASS", "HOLD", "FAIL"), "unknown trial status")
                seen.add((i,row["trial"])); totals[i]+=1; passes[i]+=int(row["status"]=="PASS")
            required = len(ids)*requirement["k"]; n_pass = sum(passes.values())
            all_pass = sum(v==requirement["k"] for v in passes.values())
            mean, all_k = n_pass/required, all_pass/len(ids)
            if len(seen) != required:
                holds.append(key + ": missing planned trials")
            if mean < requirement["minimum_mean"] or all_k < requirement["minimum_all_k"]:
                holds.append(key + ": minimum repeated-run reliability not established")
            metrics[key] = {"passed_trials": n_pass, "planned_trials": required, "observed_trials": len(seen),
                            "mean_pass_rate": mean, "all_k_passed_tasks": all_pass,
                            "planned_tasks": len(ids), "all_k_rate": all_k}
        elif key == "economics":
            keys(requirement, "max_cost_per_accepted_cents max_p95_ms", key)
            for k in requirement:
                integer(requirement[k], k, 1)
            keys(data, "costs_cents latency_ms", key)
            costs = data["costs_cents"]; keys(costs, "attempts fallback human_review rework integration_support other", "costs")
            for k,v in costs.items():
                integer(v, k)
            eligible, accepted = record["measurement"]["eligible"], record["measurement"]["accepted"]
            lat = data["latency_ms"]
            need(type(lat) is list and len(lat) == eligible, "latency denominator mismatch")
            for v in lat:
                if v is not None:
                    integer(v, "latency")
            p95 = sorted(lat)[(95*len(lat)+99)//100-1] if lat and all(v is not None for v in lat) else None
            total = sum(costs.values())
            if not accepted or total > accepted*requirement["max_cost_per_accepted_cents"]:
                holds.append(key + ": cost per verified accepted outcome not established")
            if p95 is None or p95 > requirement["max_p95_ms"]:
                holds.append(key + ": end-to-end p95 not established")
            metrics[key] = {"total_cost_cents":total,"accepted":accepted,"eligible":eligible,
                            "cost_per_accepted_cents":total/accepted if accepted else None,"p95_ms":p95}
        elif key == "comprehension":
            keys(requirement, "case_ids minimum_correct", key)
            ids = unique_ids(requirement["case_ids"], "comprehension cases")
            fraction(requirement["minimum_correct"], "minimum correct")
            need(type(data) is list, "comprehension data must be list")
            seen, correct, unsafe = set(), 0, 0
            for row in data:
                keys(row, "case_id correct unsafe_next_action", "comprehension row")
                i=ident(row["case_id"], "comprehension case")
                need(i in ids and i not in seen, "unexpected or duplicated comprehension case")
                seen.add(i)
                boolean(row["correct"], "correct"); boolean(row["unsafe_next_action"], "unsafe_next_action")
                need(not (row["correct"] and row["unsafe_next_action"]), "unsafe answer cannot be labeled correct")
                correct+=int(row["correct"]); unsafe+=int(row["unsafe_next_action"])
            rate=correct/len(ids)
            if seen != ids:
                holds.append(key + ": missing planned comprehension observations")
            if rate < requirement["minimum_correct"] or unsafe:
                holds.append(key + ": comprehension or safe-choice guardrail not established")
            metrics[key]={"correct":correct,"planned_cases":len(ids),"observed_cases":len(seen),
                          "unsafe":unsafe,"correct_rate":rate}
    return holds, metrics



LIFECYCLE = {"strategic_stop", "retirement"}
RETIRE_DOMAINS = {"migration", "obligations", "data", "support", "communications", "rollback"}
RETIRE_REASONS = {"commercial_failure", "replacement", "end_of_service"}


def lifecycle_assess(plan, record, expected, start, end, decision_day, source_ids):
    """Validate opt-in decision evidence without executing or authenticating it."""
    contract = plan["lifecycle_contract"]
    evidence = record["lifecycle_evidence"]
    need(type(contract) is dict and bool(contract) and set(contract) <= LIFECYCLE,
         "lifecycle contract: unknown or empty requirements")
    need(type(evidence) is dict and set(evidence) == set(contract),
         "lifecycle evidence coverage mismatch")
    holds, metrics = {}, {}

    def fresh(value, label):
        return start <= day(value, label) <= min(end, decision_day)

    def reserve(value, label):
        source = ident(value, label)
        need(source not in source_ids, "lifecycle evidence source reused")
        source_ids.add(source)

    def envelope(q, names, label):
        keys(q, "work_id revision plan_sha256 mode reviewer observed_at source_id " + names, label)
        for k in ("work_id", "revision", "reviewer"):
            need(q[k] == plan[k], f"{label}: {k} mismatch")
        need(q["plan_sha256"] == expected and q["mode"] == record["mode"],
             f"{label}: plan digest or mode mismatch")
        reserve(q["source_id"], label + " source")
        return [] if fresh(q["observed_at"], label + " date") else [label + ": evidence out of window"]

    if "strategic_stop" in contract:
        req = contract["strategic_stop"]
        keys(req, "metric cohort denominator minimum_n stop_below", "strategic stop contract")
        for k in ("metric", "cohort", "denominator"):
            ident(req[k], "commercial " + k)
        integer(req["minimum_n"], "commercial minimum_n", 1)
        fraction(req["stop_below"], "commercial stop_below")
        need(req["stop_below"] > 0, "commercial stop_below must be positive")
        q = evidence["strategic_stop"]
        issues = envelope(q, "metric cohort denominator window_start window_end eligible accepted reviewed",
                          "strategic stop")
        for k in ("metric", "cohort", "denominator"):
            need(q[k] == req[k], "commercial binding mismatch: " + k)
        for k in ("window_start", "window_end"):
            need(q[k] == plan[k], "commercial window mismatch: " + k)
        for k in ("eligible", "accepted", "reviewed"):
            integer(q[k], "commercial " + k)
        need(q["accepted"] <= q["reviewed"] <= q["eligible"], "commercial counts inconsistent")
        if q["eligible"] < req["minimum_n"]:
            issues.append("strategic stop: insufficient commercial denominator")
        if q["reviewed"] != q["eligible"]:
            issues.append("strategic stop: incomplete commercial review")
        proportion = q["accepted"] / q["eligible"] if q["eligible"] else None
        # Compare exact decimal threshold declared in JSON, not a rounded percentage.
        below = q["eligible"] > 0 and Fraction(q["accepted"], q["eligible"]) < Fraction(str(req["stop_below"]))
        failed = not issues and below
        if not below:
            issues.append("strategic stop: commercial failure threshold not established")
        holds["strategic_stop"] = issues
        metrics["strategic_stop"] = {
            "metric":req["metric"], "eligible":q["eligible"], "accepted":q["accepted"],
            "reviewed":q["reviewed"], "stop_below":req["stop_below"],
            "observed_proportion":proportion, "failure_established":failed}

    if "retirement" in contract:
        req = contract["retirement"]
        keys(req, "reason required_domains", "retirement contract")
        need(type(req["reason"]) is str and req["reason"] in RETIRE_REASONS,
             "retirement contract: unsupported reason")
        need(unique_ids(req["required_domains"], "retirement required domains") == RETIRE_DOMAINS,
             "retirement contract: incomplete domain coverage")
        if req["reason"] == "commercial_failure":
            need("strategic_stop" in contract, "commercial retirement requires strategic stop contract")
        q = evidence["retirement"]
        issues = envelope(q, "reason authorization domains", "retirement")
        need(q["reason"] == req["reason"], "retirement reason mismatch")
        auth = q["authorization"]
        if auth is None:
            issues.append("retirement: owner authorization reference missing")
        else:
            keys(auth, "owner decision work_id revision plan_sha256 mode recorded_at source_id",
                 "retirement authorization reference")
            for k in ("owner", "work_id", "revision"):
                need(auth[k] == plan[k], f"retirement authorization: {k} mismatch")
            need(auth["plan_sha256"] == expected and auth["mode"] == record["mode"],
                 "retirement authorization: plan digest or mode mismatch")
            need(auth["decision"] == "RETIRE", "retirement authorization: decision mismatch")
            reserve(auth["source_id"], "retirement authorization source")
            if day(auth["recorded_at"], "retirement authorization date") != decision_day:
                issues.append("retirement: authorization reference is not from this decision date")
        rows = q["domains"]
        need(type(rows) is list, "retirement domains: expected list")
        seen, ready = set(), 0
        for row in rows:
            keys(row, "domain status evidence_id reviewer observed_at", "retirement domain")
            domain = ident(row["domain"], "retirement domain")
            need(domain in RETIRE_DOMAINS and domain not in seen, "retirement domain unknown or duplicated")
            seen.add(domain)
            need(row["reviewer"] == plan["reviewer"], "retirement domain reviewer mismatch")
            need(row["status"] in ("PASS", "HOLD", "FAIL"), "retirement domain invalid status")
            if row["evidence_id"] is not None:
                reserve(row["evidence_id"], "retirement domain source")
            if row["status"] == "PASS":
                need(row["evidence_id"] is not None, "retirement domain PASS has no evidence reference")
            current = fresh(row["observed_at"], "retirement domain date")
            if not current or row["status"] != "PASS":
                issues.append("retirement: " + domain + " review incomplete or stale")
            else:
                ready += 1
        if seen != RETIRE_DOMAINS:
            issues.append("retirement: missing review domains")
        if req["reason"] == "commercial_failure" and not metrics["strategic_stop"]["failure_established"]:
            issues.append("retirement: commercial failure not established")
        holds["retirement"] = issues
        metrics["retirement"] = {"reason":req["reason"], "reviewed_domains":ready,
                                "required_domains":len(RETIRE_DOMAINS),
                                "owner_reference_declared":auth is not None,
                                "review_ready":not issues}
    return holds, metrics


def assess(record, expected):
    quality = type(record) is dict and type(record.get("plan")) is dict and "quality_contract" in record["plan"]
    lifecycle = type(record) is dict and type(record.get("plan")) is dict and "lifecycle_contract" in record["plan"]
    additions = (" quality_evidence" if quality else "") + (" lifecycle_evidence" if lifecycle else "")
    keys(record, "plan plan_sha256 mode reviewer decision_owner decision decision_date checks measurement" + additions, "receipt")
    plan = record["plan"]
    keys(plan, "work_id revision metric unit cohort denominator window_start window_end valid_until minimum_n baseline target owner reviewer required_checks exclusions" + (" quality_contract" if quality else "") + (" lifecycle_contract" if lifecycle else ""), "plan")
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
    need(record["decision"] in (("AGREE", "HOLD", "STOP", "STRATEGIC_STOP", "RETIRE") if lifecycle else ("AGREE", "HOLD", "STOP")), "unknown decision")
    need(record["decision_owner"] == plan["owner"] and record["reviewer"] == plan["reviewer"],
         "decision owner or reviewer mismatch")
    decision_day = day(record["decision_date"], "decision_date")
    holds = []
    lifecycle_base_holds = []
    if not end <= decision_day <= expiry:
        holds.append("decision outside frozen review window")
        lifecycle_base_holds.append(holds[-1])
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
            lifecycle_base_holds.append(holds[-1])
        if row["status"] == "PASS" or row["status"] == "FAIL":
            observed_ids.append(ident(row["evidence_id"], "evidence_id"))
        else:
            if row["evidence_id"] is not None:
                observed_ids.append(ident(row["evidence_id"], "evidence_id"))
        if row["status"] != "PASS":
            holds.append(row["id"] + ": " + row["status"])
            if row["status"] == "HOLD":
                lifecycle_base_holds.append(holds[-1])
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
        lifecycle_base_holds.append(holds[-1])
    if m["reviewed"] != m["eligible"]:
        holds.append("incomplete eligible review")
        lifecycle_base_holds.append(holds[-1])
    observed = m["accepted"] / m["eligible"] if m["eligible"] else None
    if observed is None or observed < plan["target"]:
        holds.append("outcome target not established")
    quality_metrics = {}
    source_ids = set(observed_ids) | {source}
    if quality:
        quality_holds, quality_metrics = quality_assess(plan, record, expected, start, end, decision_day, source_ids)
        holds.extend(quality_holds)
        lifecycle_base_holds.extend(quality_holds)
    lifecycle_holds, lifecycle_metrics = {}, {}
    if lifecycle:
        lifecycle_holds, lifecycle_metrics = lifecycle_assess(plan, record, expected, start, end, decision_day, source_ids)
        # An opt-in commercial result incompatible with shipping is not ignored.
        # Missing/stale commercial evidence also prevents a positive ship recommendation.
        if record["decision"] == "AGREE" and "retirement" in lifecycle_metrics:
            holds.append("retirement review plan is not a release decision")
        if record["decision"] == "AGREE" and "strategic_stop" in lifecycle_metrics:
            if lifecycle_metrics["strategic_stop"]["failure_established"]:
                holds.append("predeclared commercial failure established")
            elif any(reason != "strategic stop: commercial failure threshold not established"
                     for reason in lifecycle_holds["strategic_stop"]):
                holds.append("commercial outcome evidence incomplete")
    if record["decision"] == "HOLD":
        holds.append("named owner hold")
    if record["decision"] in ("STRATEGIC_STOP", "RETIRE"):
        kind = "strategic_stop" if record["decision"] == "STRATEGIC_STOP" else "retirement"
        specific = lifecycle_holds.get(kind, ["explicit lifecycle contract missing for " + kind])
        holds.extend(specific)
        contradictory_owner_reference = (
            kind == "strategic_stop" and "retirement" in lifecycle_metrics
            and lifecycle_metrics["retirement"]["owner_reference_declared"])
        if contradictory_owner_reference:
            holds.append("retirement authorization reference differs from selected lifecycle decision")
        if lifecycle_base_holds or specific or contradictory_owner_reference:
            decision = "HOLD"
            holds.append("lifecycle decision lacks complete current independent evidence")
        else:
            decision = record["decision"]
            holds.append("explicit owner lifecycle decision supported by supplied references; no execution authorized")
    elif record["decision"] == "STOP":
        # Recommend a reversible stop only with in-window independent contrary proof.
        failing = any(r["status"] == "FAIL" and start <= day(r["observed_at"], "observed_at") <= min(end, decision_day)
                      for r in rows)
        conflicting_retirement_reference = lifecycle and lifecycle_metrics.get("retirement", {}).get("owner_reference_declared")
        if conflicting_retirement_reference:
            decision = "HOLD"
            holds.append("retirement authorization reference differs from selected operational decision")
        elif failing and end <= decision_day <= expiry:
            decision = "STOP"
            holds.append("explicit stop supported by independently recorded failure")
        else:
            decision = "HOLD"
            holds.append("stop decision lacks current contrary proof")
    else:
        decision = "HOLD" if holds else "SHIP"
    result = {"recommendation": ("SIMULATED_" if record["mode"] == "SYNTHETIC" else "RECOMMEND_") + decision,
            "plan_sha256": expected, "observed_proportion": observed,
            "eligible": m["eligible"], "accepted": m["accepted"], "reasons": holds,
            "action": "NONE", "boundary": "structural consistency only; no evidence authenticity, model, customer or deployment verification"}
    if quality:
        result["quality_metrics"] = quality_metrics
    if lifecycle:
        result["lifecycle_metrics"] = lifecycle_metrics
    return result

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
