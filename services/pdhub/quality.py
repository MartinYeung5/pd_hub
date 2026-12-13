from datetime import datetime, timezone
from .models import Product, AuditResult

def audit(p: Product) -> AuditResult:
    completeness = min(1.0, len(p.features) / 4)
    age_days = max(0, (datetime.now(timezone.utc) - p.updated_at.astimezone(timezone.utc)).total_seconds() / 86400)
    freshness = max(0.0, 1 - age_days / 90)
    consistency = max(0.0, 1 - abs(p.quality_claim - completeness))
    score = round(.4 * completeness + .35 * freshness + .25 * consistency, 6)
    reasons = [] if p.consent else ["Consent is absent"]
    if not p.consent: score = 0
    return AuditResult(pseudonym_id=p.pseudonym_id, completeness=completeness, freshness=freshness, consistency=consistency, score=score, reasons=reasons)
