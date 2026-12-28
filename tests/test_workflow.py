"""Actual CLI entrypoint, positive + frozen negatives, invariant fan-out."""
import unittest, json, tempfile, subprocess, sys, hashlib, copy
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "examples/positive.json").read_text())
PIN = (ROOT / "examples/positive.plan.sha256").read_text().strip()
CLI = ROOT / "scripts/decision_gate.py"

def invoke(data, pin=PIN, raw=None):
    with tempfile.TemporaryDirectory() as tmp:
        route = Path(tmp) / "case.json"
        route.write_text(json.dumps(data) if raw is None else raw)
        p = subprocess.run([sys.executable, "-I", str(CLI), str(route), "--expected-plan-sha256", pin],
                           capture_output=True, text=True)
        assert not p.stderr, p.stderr
        return p.returncode, json.loads(p.stdout)

def actual(x, want, status=0, pin=PIN):
    code, result = invoke(x, pin)
    assert code == status and result["recommendation"] == want and result["action"] == "NONE", result
    return result

class Workflow(unittest.TestCase):
    def test_positive_frozen(self):
        x=actual(BASE,"SIMULATED_SHIP")
        self.assertEqual((x["accepted"], x["eligible"]), (18,20))
        self.assertFalse(x["reasons"])

    def test_frozen_negatives(self):
        for file,expected in (("hold-missed.json","SIMULATED_HOLD"),("stop-failure.json","SIMULATED_STOP"),
                              ("invalid-subset.json","HOLD_INVALID"),("invalid-mixed.json","HOLD_INVALID")):
            with self.subTest(file=file):
                actual(json.loads((ROOT/"examples"/file).read_text()),expected,2 if expected=="HOLD_INVALID" else 0)

    def test_all_check_positions(self):
        for i in range(len(BASE["checks"])):
            for mode in ("HOLD","FAIL"):
                with self.subTest(check=i,mode=mode):
                    x=copy.deepcopy(BASE); x["checks"][i]["status"]=mode
                    actual(x,"SIMULATED_HOLD")
            for field,value in (("revision","different"),("plan_sha256","f"*64), ("work_id","another"),
                                ("reviewer","same-person"),("evidence_mode","OBSERVED"),("stage","missing")):
                with self.subTest(check=i,field=field):
                    x=copy.deepcopy(BASE); x["checks"][i][field]=value
                    actual(x,"HOLD_INVALID",2)
            for date in ("2026-11-01","2026-12-30"):
                x=copy.deepcopy(BASE); x["checks"][i]["observed_at"]=date
                actual(x,"SIMULATED_HOLD")
            x=copy.deepcopy(BASE); x["checks"].pop(i); actual(x,"HOLD_INVALID",2)

    def test_changed_plan_even_with_self_claimed_pin(self):
        mutations={"revision":"r9","target":0.68,"minimum_n":1,"cohort":"easier-sample",
                   "denominator":"accepted-only","required_checks":BASE["plan"]["required_checks"][:1],
                   "owner":"someone","window_end":"2026-12-22"}
        for k,v in mutations.items():
            x=copy.deepcopy(BASE); x["plan"][k]=v
            h=hashlib.sha256(json.dumps(x["plan"],sort_keys=True,separators=(",",":"),ensure_ascii=True).encode()).hexdigest()
            x["plan_sha256"]=h
            for r in x["checks"]:r["plan_sha256"]=h
            x["measurement"]["plan_sha256"]=h
            actual(x,"HOLD_INVALID",2)

    def test_denominator_grid(self):
        for n in (0,1,10,19,20,21,25):
            for m in sorted({0,n//2,max(n-1,0),n}):
                for reviewed in sorted({m,n}):
                    x=copy.deepcopy(BASE); x["measurement"].update(eligible=n, accepted=m, reviewed=reviewed)
                    expected="SIMULATED_SHIP" if n>=20 and reviewed==n and m/n>=.85 else "SIMULATED_HOLD"
                    actual(x,expected)

    def test_provenance_and_decision_scope(self):
        for decision,date,expected in (("HOLD","2026-12-27","SIMULATED_HOLD"),
                ("AGREE","2027-01-10","SIMULATED_HOLD"),("STOP","2026-12-27","SIMULATED_HOLD")):
            x=copy.deepcopy(BASE);x.update(decision=decision,decision_date=date);actual(x,expected)
        x=copy.deepcopy(BASE);x["mode"]="OBSERVED";x["measurement"]["mode"]="OBSERVED"
        for row in x["checks"]:row["evidence_mode"]="OBSERVED"
        actual(x,"RECOMMEND_SHIP")  # demonstrates label only; inputs still synthetic in test
        for k,v in (("eligible",-1),("accepted",21),("reviewed",True),("cohort","different"),("revision","r2"),
                    ("denominator","other"),("source_id",BASE["checks"][0]["evidence_id"])):
            x=copy.deepcopy(BASE);x["measurement"][k]=v;actual(x,"HOLD_INVALID",2)

    def test_json_unhealthy(self):
        for s in ("null","{}", '{"a":1,"a":2}', '{"a": NaN}'):
            code, r=invoke(BASE,raw=s);self.assertEqual(code,2);self.assertEqual(r["action"],"NONE")
        actual(BASE,"HOLD_INVALID",2,"0"*64)

if __name__ == "__main__":
    unittest.main()
