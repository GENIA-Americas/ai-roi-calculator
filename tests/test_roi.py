import os

os.environ["DATABASE_URL"] = "sqlite:///./test_roi.db"

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def payload(**overrides):
    base = {
        "org_name": "Acme Test Co",
        "project_name": "Invoice Automation Pilot",
        "upfront_cost": 10000,
        "monthly_operating_cost": 200,
        "monthly_benefit": 1500,
        "time_horizon_months": 24,
        "annual_discount_rate": 0.08,
    }
    base.update(overrides)
    return base


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_create_roi_positive_case():
    resp = client.post("/roi", json=payload())
    assert resp.status_code == 201
    body = resp.json()
    assert body["net_benefit"] > 0
    assert body["payback_months"] is not None
    assert body["payback_months"] > 0


def test_no_payback_when_monthly_net_not_positive():
    resp = client.post("/roi", json=payload(monthly_benefit=100, monthly_operating_cost=200))
    assert resp.status_code == 201
    assert resp.json()["payback_months"] is None


def test_get_roi_calculation():
    created = client.post("/roi", json=payload()).json()
    resp = client.get(f"/roi/{created['id']}")
    assert resp.status_code == 200


def test_list_roi_calculations():
    client.post("/roi", json=payload())
    resp = client.get("/roi")
    assert resp.status_code == 200
    assert len(resp.json()) >= 1


def test_missing_calculation_404():
    assert client.get("/roi/999999").status_code == 404


def test_rejects_negative_cost():
    resp = client.post("/roi", json=payload(upfront_cost=-100))
    assert resp.status_code == 422
