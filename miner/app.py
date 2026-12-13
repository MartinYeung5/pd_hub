import os
from fastapi import Depends, FastAPI, HTTPException
from services.pdhub.models import ProductIn, Product, MatchRequest, MatchResult
from services.pdhub.quality import audit
from services.pdhub.security import require_signature
from services.pdhub.store import Store

app = FastAPI(title="PD Hub Miner", version="1.0.0")
store = Store(os.getenv("PD_HUB_DB", "data/miner.db"))
@app.get("/health")
def health(): return {"status": "ok", "mode": os.getenv("PD_HUB_MODE", "local")}
@app.post("/v1/products", response_model=Product, dependencies=[Depends(require_signature)])
def ingest(item: ProductIn):
    if not item.consent: raise HTTPException(422, "Explicit consent is required")
    draft = Product(**item.model_dump(), quality_score=0)
    product = draft.model_copy(update={"quality_score": audit(draft).score})
    store.put(product); return product
@app.get("/v1/products/{pid}", response_model=Product)
def get_product(pid: str):
    product = store.get(pid)
    if not product: raise HTTPException(404, "Product not found")
    return product
@app.post("/v1/matches", response_model=MatchResult, dependencies=[Depends(require_signature)])
def match(q: MatchRequest):
    candidates = [p for p in store.all() if p.quality_score >= q.minimum_quality and (not q.region or p.region == q.region) and (not q.age_bands or p.age_band in q.age_bands) and set(q.categories).issubset(p.categories)]
    candidates.sort(key=lambda p: (-p.quality_score, p.pseudonym_id))
    return MatchResult(products=candidates[:q.quantity], total_candidates=len(candidates))
