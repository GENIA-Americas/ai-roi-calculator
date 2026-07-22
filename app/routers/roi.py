from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth import get_current_org
from app.db import get_db
from app.models import RoiCalculation
from app.schemas import RoiCalculationCreate, RoiCalculationResult
from app.scoring import calculate_roi

router = APIRouter(prefix="/roi", tags=["roi"])


@router.post("", response_model=RoiCalculationResult, status_code=201)
def create_roi_calculation(
    payload: RoiCalculationCreate,
    db: Session = Depends(get_db),
    org_name: str = Depends(get_current_org),
):
    results = calculate_roi(payload)

    record = RoiCalculation(**payload.model_dump(), org_name=org_name, **results)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("/{calculation_id}", response_model=RoiCalculationResult)
def get_roi_calculation(
    calculation_id: int,
    db: Session = Depends(get_db),
    org_name: str = Depends(get_current_org),
):
    record = db.get(RoiCalculation, calculation_id)
    if record is None or record.org_name != org_name:
        raise HTTPException(status_code=404, detail="Calculation not found")
    return record


@router.get("", response_model=list[RoiCalculationResult])
def list_roi_calculations(
    db: Session = Depends(get_db),
    org_name: str = Depends(get_current_org),
):
    return (
        db.query(RoiCalculation)
        .filter(RoiCalculation.org_name == org_name)
        .order_by(RoiCalculation.created_at.desc())
        .all()
    )
