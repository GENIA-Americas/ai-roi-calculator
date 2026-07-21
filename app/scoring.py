from app.schemas import RoiCalculationCreate


def calculate_roi(payload: RoiCalculationCreate) -> dict:
    monthly_net = payload.monthly_benefit - payload.monthly_operating_cost
    total_net_over_horizon = monthly_net * payload.time_horizon_months
    net_benefit = round(total_net_over_horizon - payload.upfront_cost, 2)

    total_cost = payload.upfront_cost + payload.monthly_operating_cost * payload.time_horizon_months
    roi_percent = (
        round((net_benefit / total_cost) * 100, 2) if total_cost > 0 else 0.0
    )

    payback_months = None
    if monthly_net > 0:
        payback_months = round(payload.upfront_cost / monthly_net, 2)

    monthly_rate = (1 + payload.annual_discount_rate) ** (1 / 12) - 1 if payload.annual_discount_rate > 0 else 0.0
    npv = -payload.upfront_cost
    for month in range(1, payload.time_horizon_months + 1):
        discount_factor = (1 + monthly_rate) ** month if monthly_rate > 0 else 1.0
        npv += monthly_net / discount_factor
    npv = round(npv, 2)

    return {
        "net_benefit": net_benefit,
        "roi_percent": roi_percent,
        "payback_months": payback_months,
        "npv": npv,
    }
