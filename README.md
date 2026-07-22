# ai-roi-calculator

Part of the GENIA Americas AI Toolkit — repo #6. Builds the financial case (ROI,
payback period, NPV) for a scoped AI project.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Run
```bash
uvicorn app.main:app --reload
```
Docs at http://127.0.0.1:8000/docs

## Test
```bash
pytest tests/ -v
```
9/9 tests pass as of last verified run.

## Auth
All endpoints require an `X-API-Key` header. Keys are configured via the `API_KEYS`
env var as `key1:org_one,key2:org_two` — each key authenticates its caller as exactly
one org, and reads/writes are scoped to that org.

## API
- `POST /roi` — submit upfront cost, monthly operating cost, monthly benefit, time
  horizon, and optional annual discount rate. Returns net benefit, ROI %, payback period
  (null if the project never turns net-positive), and NPV. Org name is derived from your
  API key, not sent in the request body.
- `GET /roi/{id}` — retrieve one calculation belonging to your org.
- `GET /roi` — list calculations belonging to your org.
- `GET /health`

## Calculation notes
NPV discounts monthly net benefit using a monthly-equivalent of the annual discount rate.
This is a standard financial approximation, not a guarantee of real-world outcomes — verify
the formula in `app/scoring.py` fits your organization's finance conventions before relying
on it for real decisions.
