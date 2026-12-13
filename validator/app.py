import json, os
from pathlib import Path
from fastapi import FastAPI
from services.pdhub.models import Product, AuditResult, ScoreRequest
from services.pdhub.quality import audit

app = FastAPI(title="PD Hub Validator", version="1.0.0")
SAMPLES = Path(os.getenv("PD_HUB_SAMPLES", "data/audit_samples.jsonl")); SAMPLES.parent.mkdir(parents=True, exist_ok=True)
@app.get("/health")
def health(): return {"status":"ok", "bittensor":"mock" if os.getenv("PD_HUB_MODE", "local") == "local" else "adapter-required"}
@app.post("/v1/audits", response_model=AuditResult)
def run_audit(product: Product):
    result = audit(product)
    with SAMPLES.open("a", encoding="utf-8") as f: f.write(json.dumps({"product": product.model_dump(mode="json"), "audit": result.model_dump()}) + "\n")
    return result
@app.post("/v1/scores")
def score(req: ScoreRequest):
    validator = sum(audit(x).score for x in req.samples) / len(req.samples)
    buyer = sum(req.buyer_ratings) / len(req.buyer_ratings) if req.buyer_ratings else validator
    combined = round(.5 * validator + .5 * buyer, 6)
    return {"miner_id": req.miner_id, "validator_score": validator, "buyer_score": buyer, "combined_score": combined, "weight": combined, "submission": "mock"}
