from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class RoiCalculationCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    org_name: str = Field(min_length=1, max_length=200)
    project_name: str = Field(min_length=1, max_length=200)
    upfront_cost: float = Field(ge=0)
    monthly_operating_cost: float = Field(ge=0)
    monthly_benefit: float = Field(ge=0)
    time_horizon_months: int = Field(ge=1, le=600)
    annual_discount_rate: float = Field(ge=0, le=1, default=0.0)


class RoiCalculationResult(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    org_name: str
    project_name: str
    upfront_cost: float
    monthly_operating_cost: float
    monthly_benefit: float
    time_horizon_months: int
    annual_discount_rate: float
    net_benefit: float
    roi_percent: float
    payback_months: Optional[float]
    npv: float
    created_at: datetime
