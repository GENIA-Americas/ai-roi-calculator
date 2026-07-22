import os

os.environ["DATABASE_URL"] = "sqlite:///./test_roi.db"
os.environ["API_KEYS"] = "devkey1:acme_corp,devkey2:globex_inc"

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

ACME_HEADERS = {"X-API-Key": "devkey1"}
GLOBEX_HEADERS = {"X-API-Key": "devkey2"}


def payload(**overrides):
    base = {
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


def test_create_roi_requires_api_key():
    resp = client.post("/roi", json=payload())
    assert resp.status_code == 401


def test_create_roi_positive_case():
    resp = client.post("/roi", json=payload(), headers=ACME_HEADERS)
    assert resp.status_code == 201
    body = resp.json()
    assert body["org_name"] == "acme_corp"
    assert body["net_benefit"] > 0
    assert body["payback_months"] is not None
    assert body["payback_months"] > 0


def test_no_payback_when_monthly_net_not_positive():
    resp = client.post(
        "/roi", json=payload(monthly_benefit=100, monthly_operating_cost=200), headers=ACME_HEADERS
    )
    assert resp.status_code == 201
    assert resp.json()["payback_months"] is None


def test_get_roi_calculation():
    created = client.post("/roi", json=payload(), headers=ACME_HEADERS).json()
    resp = client.get(f"/roi/{created['id']}", headers=ACME_HEADERS)
    assert resp.status_code == 200


def test_cannot_read_another_orgs_calculation():
    created = client.post("/roi", json=payload(), headers=ACME_HEADERS).json()
    resp = client.get(f"/roi/{created['id']}", headers=GLOBEX_HEADERS)
    assert resp.status_code == 404


def test_list_only_returns_own_org():
    client.post("/roi", json=payload(), headers=ACME_HEADERS)
    client.post("/roi", json=payload(), headers=GLOBEX_HEADERS)

    acme_list = client.get("/roi", headers=ACME_HEADERS).json()
    assert all(item["org_name"] == "acme_corp" for item in acme_list)


def test_missing_calculation_404():
    assert client.get("/roi/999999", headers=ACME_HEADERS).status_code == 404


def test_rejects_negative_cost():
    resp = client.post("/roi", json=payload(upfront_cost=-100), headers=ACME_HEADERS)
    assert resp.status_code == 422
