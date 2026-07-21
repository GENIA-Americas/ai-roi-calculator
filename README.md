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
7/7 tests pass as of last verified run.

## API
- `POST /roi` — submit upfront cost, monthly operating cost, monthly benefit, time
  horizon, and optional annual discount rate. Returns net benefit, ROI %, payback period
  (null if the project never turns net-positive), and NPV.
- `GET /roi/{id}` — retrieve one calculation.
- `GET /roi` — list all.
- `GET /health`

## Calculation notes
NPV discounts monthly net benefit using a monthly-equivalent of the annual discount rate.
This is a standard financial approximation, not a guarantee of real-world outcomes — verify
the formula in `app/scoring.py` fits your organization's finance conventions before relying
on it for real decisions.
