from typing import Optional
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.models.user import Alert, AlertSeverity, Zone


def create_alert_for_zone(
    db: Session,
    zone: Zone,
    title: str,
    message: str,
    severity: AlertSeverity = AlertSeverity.MEDIUM
) -> Alert:
    """Create an alert for a zone."""
    alert = Alert(
        title=title,
        message=message,
        zone_id=zone.id,
        severity=severity
    )
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return alert


def check_and_create_alerts(db: Session):
    """
    Check zone conditions and create alerts if thresholds crossed.
    Called after zone updates.
    """
    from app.models.user import ZoneLabel
    
    red_zones = db.query(Zone).filter(Zone.label == ZoneLabel.RED).all()
    
    for zone in red_zones:
        # Check if alert already exists for this zone in last 24h
        recent_alert = db.query(Alert).filter(
            Alert.zone_id == zone.id,
            Alert.created_at >= datetime.utcnow() - timedelta(hours=24)
        ).first()
        
        if not recent_alert:
            create_alert_for_zone(
                db,
                zone,
                f"High Risk Alert: {zone.name}",
                f"The {zone.name} area has been flagged as HIGH RISK. "
                f"Please take necessary precautions and avoid untreated water sources.",
                AlertSeverity.HIGH
            )

