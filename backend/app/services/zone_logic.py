from typing import List, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from app.models.user import Report, Zone, ZoneLabel


def update_zones_from_reports(db: Session, hysteresis: float = 0.1):
    """
    Aggregate recent reports per zone and update zone labels/confidence.
    Uses hysteresis to avoid flapping.
    """
    # Get reports from last 7 days
    cutoff = datetime.utcnow() - timedelta(days=7)
    
    # Get all zones
    zones = db.query(Zone).all()
    
    for zone in zones:
        # Get reports within zone bounds (simplified: check if point in polygon)
        zone_reports = db.query(Report).filter(
            Report.created_at >= cutoff
        ).all()
        
        # Filter reports that fall within this zone's GeoJSON
        relevant_reports = []
        for report in zone_reports:
            if point_in_polygon(report.geo_lat, report.geo_lng, zone.geojson):
                relevant_reports.append(report)
        
        if not relevant_reports:
            continue
        
        # Calculate average risk score for reports in this zone
        risk_scores = []
        for report in relevant_reports:
            from app.ml.risk_scorer import predict
            result = predict({
                "symptoms": report.symptoms,
                "env": report.env
            })
            risk_scores.append(result["risk_score"])
        
        avg_risk = sum(risk_scores) / len(risk_scores)
        confidence = min(len(relevant_reports) / 20.0, 1.0)  # Confidence based on sample size
        
        # Determine new label with hysteresis
        current_label_value = {"RED": 0.7, "YELLOW": 0.4, "GREEN": 0.0}[zone.label.value]
        
        if avg_risk >= 0.7 + hysteresis:
            new_label = ZoneLabel.RED
        elif avg_risk >= 0.4 + hysteresis:
            new_label = ZoneLabel.YELLOW
        elif avg_risk < 0.4 - hysteresis:
            new_label = ZoneLabel.GREEN
        else:
            # Hysteresis: keep current label if within margin
            new_label = zone.label
        
        # Update zone if changed
        if new_label != zone.label or abs(zone.confidence - confidence) > 0.1:
            zone.label = new_label
            zone.confidence = confidence
            zone.updated_at = datetime.utcnow()
            db.commit()


def point_in_polygon(lat: float, lng: float, geojson: Dict[str, Any]) -> bool:
    """
    Check if point (lat, lng) is inside GeoJSON geometry.
    Simplified version - assumes Polygon geometry.
    """
    geometry = geojson
    if geojson.get("type") == "Feature":
        geometry = geojson.get("geometry", {})
    
    geom_type = geometry.get("type")
    coordinates = geometry.get("coordinates", [])
    
    if geom_type == "Polygon":
        # Polygon coordinates: [[[lng, lat], ...]]
        ring = coordinates[0]  # Outer ring
        return point_in_ring(lng, lat, ring)
    elif geom_type == "MultiPolygon":
        # MultiPolygon: [[[[lng, lat], ...]]]
        for polygon in coordinates:
            if point_in_ring(lng, lat, polygon[0]):
                return True
        return False
    
    return False


def point_in_ring(lng: float, lat: float, ring: List[List[float]]) -> bool:
    """Ray casting algorithm for point in polygon."""
    inside = False
    j = len(ring) - 1
    
    for i in range(len(ring)):
        xi, yi = ring[i]
        xj, yj = ring[j]
        
        if ((yi > lat) != (yj > lat)) and (lng < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    
    return inside

