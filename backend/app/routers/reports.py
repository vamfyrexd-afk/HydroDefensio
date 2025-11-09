from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.deps import get_current_user
from app.db.session import get_db
from app.models.user import Report, User
from app.schemas import ReportCreate, ReportResponse
from app.services.zone_logic import update_zones_from_reports
from app.services.alerts import check_and_create_alerts

router = APIRouter(prefix="/reports", tags=["reports"])


@router.post("", response_model=ReportResponse, status_code=status.HTTP_201_CREATED)
def create_report(
    report_data: ReportCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new symptom report."""
    # Create report
    report = Report(
        user_id=current_user.id,
        geo_lat=report_data.geo_lat,
        geo_lng=report_data.geo_lng,
        symptoms=report_data.symptoms,
        env=report_data.env
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    
    # Update zones based on new report
    update_zones_from_reports(db)
    
    # Check for alerts
    check_and_create_alerts(db)
    
    return ReportResponse.model_validate(report)


@router.get("", response_model=List[ReportResponse])
def list_reports(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List reports (user's own reports, or all if admin)."""
    query = db.query(Report)
    if current_user.role.value != "ADMIN":
        query = query.filter(Report.user_id == current_user.id)
    
    reports = query.offset(skip).limit(limit).all()
    return [ReportResponse.model_validate(r) for r in reports]

