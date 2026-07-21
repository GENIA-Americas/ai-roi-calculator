from datetime import datetime, timezone

from sqlalchemy import DateTime, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class RoiCalculation(Base):
    __tablename__ = "roi_calculations"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    org_name: Mapped[str] = mapped_column(String, index=True)
    project_name: Mapped[str] = mapped_column(String)

    upfront_cost: Mapped[float] = mapped_column(Float)
    monthly_operating_cost: Mapped[float] = mapped_column(Float)
    monthly_benefit: Mapped[float] = mapped_column(Float)
    time_horizon_months: Mapped[int] = mapped_column(Integer)
    annual_discount_rate: Mapped[float] = mapped_column(Float, default=0.0)

    net_benefit: Mapped[float] = mapped_column(Float)
    roi_percent: Mapped[float] = mapped_column(Float)
    payback_months: Mapped[float | None] = mapped_column(Float, nullable=True)
    npv: Mapped[float] = mapped_column(Float)

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(timezone.utc)
    )
