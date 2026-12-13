# PD Hub

* DEMO (Youtube - 2 mins): https://youtu.be/gx0iC2kB-l0

* ScreenCap 1
![alt text](https://github.com/MartinYeung5/pd_hub/blob/main/image/image1.png)

* ScrennCap 2
![alt text](https://github.com/MartinYeung5/pd_hub/blob/main/image/image2.png)

* PD Hub is a privacy-aware, for pseudonymous data products. It includes a Next.js buyer dashboard, a Python miner index and matching service, a Python validator scoring service, seed data, tests, and mock network status.

## Local development

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
export PYTHONPATH=$PWD
uvicorn miner.app:app --reload --port 8000
uvicorn validator.app:app --reload --port 8001
pytest -q
```

Open `/docs` for generated OpenAPI schemas. Run both services with `docker compose up --build`.

## Behavior

The miner validates consent and bounded features, calculates quality, persists products in SQLite, and performs deterministic filtering and ranking. The validator audits completeness, freshness, and claim consistency; combines independent audit and buyer ratings 50/50; and appends reproducible audit evidence to JSONL.

Authentication is off locally. Set `PD_HUB_AUTH=on` and `PD_HUB_SHARED_SECRET` to require timestamped HMAC headers. The included header-only dependency is a development safeguard; production ingress must verify the signature against the raw request body, enforce TLS, rate limits, replay storage, and secret rotation.

## Bittensor boundary

`services/pdhub/bittensor_adapter.py` deliberately isolates chain publication. Local scoring returns a mock submission and does not move funds. Implement and separately integration-test `WeightPublisher` against the exact deployed Bittensor SDK version, wallet, network, netuid, commit-reveal settings, and operational policy. Never expose coldkeys to these HTTP services.

## Sample data

`data/products.json` is deterministic synthetic input. Audit samples are persisted in `data/audit_samples.jsonl`.
