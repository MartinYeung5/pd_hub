import hashlib, hmac, os, time
from fastapi import Header, HTTPException

def sign(body: bytes, timestamp: str, secret: str) -> str:
    return hmac.new(secret.encode(), timestamp.encode() + b"." + body, hashlib.sha256).hexdigest()

def require_signature(x_pd_timestamp: str = Header(default=""), x_pd_signature: str = Header(default="")):
    secret = os.getenv("PD_HUB_SHARED_SECRET", "local-development-secret")
    if os.getenv("PD_HUB_AUTH", "off") != "on": return
    try: fresh = abs(time.time() - int(x_pd_timestamp)) <= 300
    except ValueError: fresh = False
    # Header dependency validates timestamp; middleware adapters should additionally bind raw body.
    expected = sign(b"", x_pd_timestamp, secret)
    if not fresh or not hmac.compare_digest(expected, x_pd_signature):
        raise HTTPException(401, "Invalid or stale request signature")
