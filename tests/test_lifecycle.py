"""Actual CLI machine fixtures for opt-in strategic stop and retirement."""
import copy,hashlib,json,unittest
from test_workflow import BASE,ROOT,actual,invoke
DOMAIN=('migration','obligations','data','support','communications','rollback')
def digest(data):
    return hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()).hexdigest()
def fixture(decision='STRATEGIC_STOP',retirement=False,reason='commercial_failure'):
    x=copy.deepcopy(BASE);p=x['plan']
    p['revision']='fictional-lifecycle-v1'
    p['lifecycle_contract']={'strategic_stop':{'metric':'paid-conversion','cohort':'first-eligible-fictional-buyers','denominator':'all-eligible-offers','minimum_n':20,'stop_below':0.25}}
    if retirement:p['lifecycle_contract']['retirement']={'reason':reason,'required_domains':list(DOMAIN)}
    h=digest(p);x['plan_sha256']=h;x['decision']=decision
    for row in x['checks']+[x['measurement']]:
        row['revision']=p['revision'];row['plan_sha256']=h
    common={'work_id':p['work_id'],'revision':p['revision'],'plan_sha256':h,'mode':x['mode'],'reviewer':p['reviewer'],'observed_at':p['window_end']}
    x['lifecycle_evidence']={'strategic_stop':{**common,'source_id':'fictional-commercial-evidence','metric':'paid-conversion','cohort':'first-eligible-fictional-buyers','denominator':'all-eligible-offers','window_start':p['window_start'],'window_end':p['window_end'],'eligible':20,'accepted':4,'reviewed':20}}
    if retirement:
        x['lifecycle_evidence']['retirement']={**common,'source_id':'fictional-retirement-rationale','reason':reason,
           'authorization':{'owner':p['owner'],'decision':'RETIRE','work_id':p['work_id'],'revision':p['revision'],'plan_sha256':h,'mode':x['mode'],'recorded_at':x['decision_date'],'source_id':'fictional-owner-retirement-note'},
           'domains':[{'domain':d,'status':'PASS','evidence_id':'fictional-domain-'+d,'reviewer':p['reviewer'],'observed_at':p['window_end']} for d in DOMAIN]}
    return x,h
class Lifecycle(unittest.TestCase):
    def test_strategic_failure_with_all_technical_checks_pass(self):
        x,h=fixture();r=actual(x,'SIMULATED_STRATEGIC_STOP',pin=h)
        self.assertEqual(r['lifecycle_metrics']['strategic_stop']['observed_proportion'],0.2)
        self.assertEqual(r['observed_proportion'],0.9)
    def test_retirement_review_only(self):
        x,h=fixture('RETIRE',True)
        r=actual(x,'SIMULATED_RETIRE',pin=h)
        self.assertEqual(r['lifecycle_metrics']['retirement']['reviewed_domains'],6)
        self.assertEqual(r['action'],'NONE')

# Direct pure entry point property tests plus actual CLI path cases.
import importlib.util
spec=importlib.util.spec_from_file_location('decision_gate',ROOT/'scripts/decision_gate.py')
gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate)

def repin(x):
    h=digest(x['plan']);x['plan_sha256']=h
    for row in x['checks']+[x['measurement']]+list(x.get('quality_evidence',{}).values())+list(x.get('lifecycle_evidence',{}).values()):
        row['plan_sha256']=h
        row['revision']=x['plan']['revision']
    if 'retirement' in x.get('lifecycle_evidence',{}) and x['lifecycle_evidence']['retirement']['authorization']:
        a=x['lifecycle_evidence']['retirement']['authorization'];a['plan_sha256']=h;a['revision']=x['plan']['revision']
    return h

class LifecycleProperties(unittest.TestCase):
    def pure(self,x,pin,want):
        r=gate.assess(x,pin)
        self.assertEqual(r['recommendation'],want);self.assertEqual(r['action'],'NONE')
        return r

    def test_commercial_exact_threshold_grid(self):
        for n in (0,1,19,20,21,24,25,40,120):
            for accepted in sorted({0,n//4,max(0,(n+3)//4-1),(n+3)//4,n}):
                for reviewed in sorted({accepted,n}):
                    x,h=fixture();q=x['lifecycle_evidence']['strategic_stop'];q.update(eligible=n,accepted=accepted,reviewed=reviewed)
                    ready=n>=20 and reviewed==n and accepted*4<n
                    result=self.pure(x,h,'SIMULATED_STRATEGIC_STOP' if ready else 'SIMULATED_HOLD')
                    self.assertEqual(result['lifecycle_metrics']['strategic_stop']['failure_established'],ready)
        x,h=fixture();x['lifecycle_evidence']['strategic_stop'].update(eligible=20,accepted=5,reviewed=20)
        actual(x,'SIMULATED_HOLD',pin=h)

    def test_commercial_explicit_choice(self):
        x,h=fixture();x['decision']='STOP';actual(x,'SIMULATED_HOLD',pin=h)
        x,h=fixture();x['decision']='AGREE';actual(x,'SIMULATED_HOLD',pin=h)
        x['lifecycle_evidence']['strategic_stop']['accepted']=6;actual(x,'SIMULATED_SHIP',pin=h)
        x,h=fixture();x['checks'][0]['status']='HOLD';actual(x,'SIMULATED_HOLD',pin=h)
        x,h=fixture();x['checks'][0]['observed_at']='2026-12-19';actual(x,'SIMULATED_HOLD',pin=h)
        x,h=fixture();x['checks'][0]['status']='FAIL';actual(x,'SIMULATED_STRATEGIC_STOP',pin=h)
        x,h=fixture();x['measurement']['reviewed']=19;actual(x,'SIMULATED_HOLD',pin=h)
        x,h=fixture();x['decision_date']='2027-01-01';actual(x,'SIMULATED_HOLD',pin=h)
        x,h=fixture();x['lifecycle_evidence']['strategic_stop']['observed_at']='2026-12-19';actual(x,'SIMULATED_HOLD',pin=h)

    def test_commercial_binding_mutations(self):
        for k,v in [('work_id','other'),('revision','other'),('plan_sha256','f'*64),('mode','OBSERVED'),('reviewer','wrong'),
                    ('source_id',BASE['measurement']['source_id']),('metric','other'),('cohort','other'),('denominator','only-paid'),
                    ('window_start','2026-12-21'),('window_end','2026-12-25'),('eligible',True),('accepted',21),('reviewed',3)]:
            x,h=fixture();x['lifecycle_evidence']['strategic_stop'][k]=v
            with self.assertRaises(ValueError):gate.assess(x,h)
        x,h=fixture();x['plan']['lifecycle_contract']['strategic_stop']['stop_below']=0.9
        newpin=repin(x);self.assertNotEqual(newpin,h);actual(x,'HOLD_INVALID',2,pin=h)

    def test_retirement_review_domain_fanout(self):
        for i in range(len(DOMAIN)):
            for mode in ('HOLD','FAIL'):
                x,h=fixture('RETIRE',True);x['lifecycle_evidence']['retirement']['domains'][i]['status']=mode
                self.pure(x,h,'SIMULATED_HOLD')
            x,h=fixture('RETIRE',True);x['lifecycle_evidence']['retirement']['domains'][i]['observed_at']='2026-12-19'
            self.pure(x,h,'SIMULATED_HOLD')
            x,h=fixture('RETIRE',True);x['lifecycle_evidence']['retirement']['domains'].pop(i)
            self.pure(x,h,'SIMULATED_HOLD')
            for k,v in [('domain','unknown-domain'),('reviewer','not-reviewer'),('evidence_id',BASE['measurement']['source_id']),('evidence_id',None),('status','UNKNOWN')]:
                x,h=fixture('RETIRE',True);x['lifecycle_evidence']['retirement']['domains'][i][k]=v
                with self.assertRaises(ValueError):gate.assess(x,h)
        x,h=fixture('RETIRE',True);x['lifecycle_evidence']['retirement']['domains'][0]['evidence_id']=x['lifecycle_evidence']['retirement']['source_id']
        actual(x,'HOLD_INVALID',2,pin=h)

    def test_retirement_owner_and_reason_bindings(self):
        for key,value in [('owner','someone-else'),('decision','AGREE'),('work_id','other'),('revision','r9'),
                          ('plan_sha256','a'*64),('mode','OBSERVED'),('source_id',BASE['measurement']['source_id'])]:
            x,h=fixture('RETIRE',True);x['lifecycle_evidence']['retirement']['authorization'][key]=value
            with self.assertRaises(ValueError):gate.assess(x,h)
        x,h=fixture('RETIRE',True);x['lifecycle_evidence']['retirement']['authorization']=None;actual(x,'SIMULATED_HOLD',pin=h)
        x,h=fixture('RETIRE',True);x['lifecycle_evidence']['retirement']['authorization']['recorded_at']='2026-12-26';actual(x,'SIMULATED_HOLD',pin=h)
        x,h=fixture('RETIRE',True);x['lifecycle_evidence']['strategic_stop']['accepted']=6;actual(x,'SIMULATED_HOLD',pin=h)
        x,h=fixture('RETIRE',True);x['lifecycle_evidence']['retirement']['reason']='replacement';actual(x,'HOLD_INVALID',2,pin=h)
        x,h=fixture('RETIRE',True);x['decision']='AGREE';actual(x,'SIMULATED_HOLD',pin=h)
        x,h=fixture('RETIRE',True);x['decision']='STRATEGIC_STOP';actual(x,'SIMULATED_HOLD',pin=h)
        x,h=fixture('RETIRE',True);x['decision']='STOP';x['checks'][0]['status']='FAIL';actual(x,'SIMULATED_HOLD',pin=h)
        for reason in ('replacement','end_of_service'):
            x,h=fixture('RETIRE',True,reason)
            del x['plan']['lifecycle_contract']['strategic_stop'];del x['lifecycle_evidence']['strategic_stop']
            actual(x,'SIMULATED_RETIRE',pin=repin(x))
        x,h=fixture('RETIRE',True)
        del x['plan']['lifecycle_contract']['strategic_stop'];del x['lifecycle_evidence']['strategic_stop']
        actual(x,'HOLD_INVALID',2,pin=repin(x))

    def test_mode_and_legacy_compatibility(self):
        for decision,retirement in [('STRATEGIC_STOP',False),('RETIRE',True)]:
            x,h=fixture(decision,retirement);x['mode']='OBSERVED'
            x['measurement']['mode']='OBSERVED'
            for r in x['checks']:r['evidence_mode']='OBSERVED'
            for q in x['lifecycle_evidence'].values():q['mode']='OBSERVED'
            if retirement:x['lifecycle_evidence']['retirement']['authorization']['mode']='OBSERVED'
            actual(x,'RECOMMEND_'+decision,pin=h) # structural label demo; synthetic inputs remain fictional.
        for d in ('STRATEGIC_STOP','RETIRE'):
            x=copy.deepcopy(BASE);x['decision']=d
            actual(x,'HOLD_INVALID',2)
        actual(BASE,'SIMULATED_SHIP')

    def test_quality_source_cannot_be_reused(self):
        q=json.loads((ROOT/'examples/quality-positive.json').read_text())
        x,h=fixture()
        x['plan']['quality_contract']=q['plan']['quality_contract']
        x['quality_evidence']=q['quality_evidence']
        # Align frozen synthetic evidence with existing work/reviewer IDs.
        for v in x['quality_evidence'].values():
            v['work_id']=x['plan']['work_id'];v['reviewer']=x['plan']['reviewer']
        h=repin(x)
        actual(x,'SIMULATED_STRATEGIC_STOP',pin=h)
        x['lifecycle_evidence']['strategic_stop']['source_id']=next(iter(x['quality_evidence'].values()))['source_id']
        actual(x,'HOLD_INVALID',2,pin=h)

if __name__=='__main__':unittest.main()
