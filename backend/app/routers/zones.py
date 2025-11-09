from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import Zone
from app.schemas import ZoneResponse, ZoneGeoJSON

router = APIRouter(prefix="/zones", tags=["zones"])


@router.get("", response_model=ZoneGeoJSON)
def get_zones(db: Session = Depends(get_db)):
    """Get all zones as GeoJSON FeatureCollection."""
    zones = db.query(Zone).all()
    
    features = []
    for zone in zones:
        geojson = zone.geojson.copy()
        if geojson.get("type") == "Feature":
            feature = geojson
        else:
            feature = {
                "type": "Feature",
                "geometry": geojson,
                "properties": {}
            }
        
        feature["properties"].update({
            "id": zone.id,
            "name": zone.name,
            "label": zone.label.value,
            "confidence": zone.confidence
        })
        features.append(feature)
    
    return ZoneGeoJSON(features=features)


@router.get("/{zone_id}", response_model=ZoneResponse)
def get_zone(zone_id: int, db: Session = Depends(get_db)):
    """Get a specific zone by ID."""
    zone = db.query(Zone).filter(Zone.id == zone_id).first()
    if not zone:
        raise HTTPException(status_code=404, detail="Zone not found")
    return ZoneResponse.model_validate(zone)

