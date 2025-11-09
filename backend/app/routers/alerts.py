from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta
from app.core.deps import get_current_admin
from app.db.session import get_db
from app.models.user import Alert, Report, Zone, ZoneLabel
from app.schemas import AlertCreate, AlertResponse

router = APIRouter(prefix="/alerts", tags=["alerts"])


@router.get("", response_model=List[AlertResponse])
def list_alerts(
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """List recent alerts."""
    alerts = db.query(Alert).order_by(Alert.created_at.desc()).offset(skip).limit(limit).all()
    return [AlertResponse.model_validate(a) for a in alerts]


@router.post("", response_model=AlertResponse, status_code=status.HTTP_201_CREATED)
def create_alert(
    alert_data: AlertCreate,
    db: Session = Depends(get_db),
    admin: Depends(get_current_admin) = None
):
    """Create a new alert (admin only)."""
    alert = Alert(
        title=alert_data.title,
        message=alert_data.message,
        zone_id=alert_data.zone_id,
        severity=alert_data.severity
    )
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return AlertResponse.model_validate(alert)

