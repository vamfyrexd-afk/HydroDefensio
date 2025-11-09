from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from app.core.deps import get_current_admin
from app.db.session import get_db
from app.models.user import Report, Zone, ZoneLabel, Alert
from app.schemas import DashboardResponse

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/dashboard", response_model=DashboardResponse)
def get_dashboard(
    db: Session = Depends(get_db),
    admin = Depends(get_current_admin)
):
    """Get admin dashboard KPIs."""
    # Total reports
    total_reports = db.query(Report).count()
    
    # Zone counts
    red_zones = db.query(Zone).filter(Zone.label == ZoneLabel.RED).count()
    yellow_zones = db.query(Zone).filter(Zone.label == ZoneLabel.YELLOW).count()
    green_zones = db.query(Zone).filter(Zone.label == ZoneLabel.GREEN).count()
    
    # Recent alerts (last 7 days)
    recent_alerts_count = db.query(Alert).filter(
        Alert.created_at >= datetime.utcnow() - timedelta(days=7)
    ).count()
    
    # Reports trend (last 7 days)
    reports_trend = []
    for i in range(7):
        date = datetime.utcnow() - timedelta(days=6-i)
        start = date.replace(hour=0, minute=0, second=0, microsecond=0)
        end = start + timedelta(days=1)
        
        count = db.query(Report).filter(
            Report.created_at >= start,
            Report.created_at < end
        ).count()
        
        reports_trend.append({
            "date": start.date().isoformat(),
            "count": count
        })
    
    return DashboardResponse(
        total_reports=total_reports,
        red_zones=red_zones,
        yellow_zones=yellow_zones,
        green_zones=green_zones,
        recent_alerts_count=recent_alerts_count,
        reports_trend=reports_trend
    )

