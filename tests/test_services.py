import os
os.environ["PD_HUB_DB"] = ":memory:"
from fastapi.testclient import TestClient
from miner.app import app as miner
from validator.app import app as validator
BASE={"pseudonym_id":"person_001","region":"HK","age_band":"25-34","categories":["media"],"features":{"a":1,"b":2,"c":3,"d":4},"updated_at":"2026-12-01T00:00:00Z","consent":True,"quality_claim":1}
def test_ingest_match_and_audit():
    m=TestClient(miner); v=TestClient(validator)
    product=m.post('/v1/products',json=BASE).json()
    assert product['quality_score'] > 0
    result=m.post('/v1/matches',json={"categories":["media"],"quantity":1}).json()
    assert result['total_candidates']==1
    assert v.post('/v1/audits',json=product).status_code==200
def test_rejects_no_consent():
    bad={**BASE,"pseudonym_id":"person_002","consent":False}
    assert TestClient(miner).post('/v1/products',json=bad).status_code==422
