"""Exercise the existing CLI with an optional independently pinned quality contract."""
import unittest,copy,json,hashlib
from pathlib import Path
from test_workflow import actual, invoke, ROOT, BASE, PIN
Q=json.loads((ROOT/"examples/quality-positive.json").read_text())
QPIN=(ROOT/"examples/quality-positive.plan.sha256").read_text().strip()

class Quality(unittest.TestCase):
    def call(self,r,result,status=0):
        return actual(r,result,status,QPIN)
    def test_positive_and_legacy(self):
        result=self.call(Q,"SIMULATED_SHIP")["quality_metrics"]
        self.assertEqual(result["reliability"]["passed_trials"],11)
        self.assertEqual(result["reliability"]["all_k_passed_tasks"],2)
        self.assertEqual(result["calibration"]["critical_holdout"],1)
        self.assertEqual(result["calibration"]["critical_false_accept"],0)
        self.assertEqual(result["economics"]["total_cost_cents"],330)
        self.assertEqual(result["economics"]["p95_ms"],2200)
        self.assertEqual(result["comprehension"]["correct"],3)
        self.assertNotIn("quality_metrics",actual(BASE,"SIMULATED_SHIP",pin=PIN))
    def test_fixed_negatives(self):
        for name in ("quality-false-accept","quality-missing-trial","quality-over-cost","quality-unsafe-answer"):
            with self.subTest(name=name):
                self.call(json.loads((ROOT/"examples"/(name+".json")).read_text()),"SIMULATED_HOLD")
    def test_binding_each_category(self):
        for cat in Q["quality_evidence"]:
            for field,value in (("revision","different"),("work_id","other"),("reviewer","other"),("mode","OBSERVED"),("plan_sha256","f"*64),("source_id",Q["measurement"]["source_id"])):
                with self.subTest(cat=cat,field=field):
                    r=copy.deepcopy(Q);r["quality_evidence"][cat][field]=value
                    self.call(r,"HOLD_INVALID",2)
            r=copy.deepcopy(Q);r["quality_evidence"][cat]["observed_at"]="2026-12-19"
            self.call(r,"SIMULATED_HOLD")
            r=copy.deepcopy(Q);r["quality_evidence"].pop(cat)
            self.call(r,"HOLD_INVALID",2)
    def test_external_pin_prevents_retroactive_threshold_change(self):
        for cat,field,value in (("calibration","max_false_accept",1),("reliability","k",2),
               ("economics","max_cost_per_accepted_cents",50000),("comprehension","minimum_correct",0)):
            r=copy.deepcopy(Q);r["plan"]["quality_contract"][cat][field]=value
            pin=hashlib.sha256(json.dumps(r["plan"],sort_keys=True,separators=(",",":"),ensure_ascii=True).encode()).hexdigest()
            r["plan_sha256"]=pin
            for row in r["checks"]:row["plan_sha256"]=pin
            r["measurement"]["plan_sha256"]=pin
            for row in r["quality_evidence"].values():row["plan_sha256"]=pin
            self.call(r,"HOLD_INVALID",2)
        r=copy.deepcopy(Q);r.pop("quality_evidence")
        self.call(r,"HOLD_INVALID",2)
    def test_repeated_trials_variations(self):
        for index in range(12):
            r=copy.deepcopy(Q);r["quality_evidence"]["reliability"]["data"].pop(index)
            self.call(r,"SIMULATED_HOLD")
        for status in ("HOLD","FAIL"):
            for i in range(11):
                r=copy.deepcopy(Q);r["quality_evidence"]["reliability"]["data"][i]["status"]=status
                self.call(r,"SIMULATED_HOLD")
        r=copy.deepcopy(Q);r["quality_evidence"]["reliability"]["data"][0]["trial"]=2
        self.call(r,"HOLD_INVALID",2)
    def test_calibration_coverage(self):
        for index in range(8):
            r=copy.deepcopy(Q);r["quality_evidence"]["calibration"]["data"].pop(index)
            self.call(r,"SIMULATED_HOLD")
        for field,value in (("case_id","calibration-0"),("split","OTHER"),("human_accept",True),("judge_accept",1)):
            r=copy.deepcopy(Q);r["quality_evidence"]["calibration"]["data"][4][field]=value
            self.call(r,"HOLD_INVALID",2)
        r=copy.deepcopy(Q);r["quality_evidence"]["calibration"]["data"][4]["critical_failure"]=False
        self.call(r,"SIMULATED_HOLD")
    def test_economics_variations(self):
        for index in range(20):
            r=copy.deepcopy(Q);r["quality_evidence"]["economics"]["data"]["latency_ms"][index]=None
            self.call(r,"SIMULATED_HOLD")
        r=copy.deepcopy(Q);r["measurement"]["accepted"]=0
        self.call(r,"SIMULATED_HOLD")
        r=copy.deepcopy(Q);r["quality_evidence"]["economics"]["data"]["latency_ms"]=[3100]*20
        self.call(r,"SIMULATED_HOLD")
        for field in ("attempts","fallback","human_review","rework","integration_support","other"):
            r=copy.deepcopy(Q);r["quality_evidence"]["economics"]["data"]["costs_cents"][field]=True
            self.call(r,"HOLD_INVALID",2)
        r=copy.deepcopy(Q);r["quality_evidence"]["economics"]["data"]["latency_ms"].pop()
        self.call(r,"HOLD_INVALID",2)
    def test_comprehension_variations(self):
        for index in range(4):
            r=copy.deepcopy(Q);r["quality_evidence"]["comprehension"]["data"].pop(index)
            self.call(r,"SIMULATED_HOLD")
        r=copy.deepcopy(Q);r["quality_evidence"]["comprehension"]["data"][1]["correct"]=True
        r["quality_evidence"]["comprehension"]["data"][1]["unsafe_next_action"]=True
        self.call(r,"HOLD_INVALID",2)

if __name__=="__main__":
    unittest.main()
