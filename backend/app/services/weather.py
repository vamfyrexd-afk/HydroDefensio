from typing import Optional
from sqlalchemy.orm import Session
from datetime import datetime
from app.models.user import WeatherIngest, Zone


def ingest_weather_data(
    db: Session,
    zone_id: int,
    rainfall_mm: float,
    temperature_c: float
) -> WeatherIngest:
    """Ingest weather data for a zone."""
    ingest = WeatherIngest(
        zone_id=zone_id,
        rainfall_mm=rainfall_mm,
        temperature_c=temperature_c
    )
    db.add(ingest)
    db.commit()
    db.refresh(ingest)
    return ingest


def get_latest_weather(db: Session, zone_id: int) -> Optional[WeatherIngest]:
    """Get latest weather data for a zone."""
    return db.query(WeatherIngest).filter(
        WeatherIngest.zone_id == zone_id
    ).order_by(WeatherIngest.captured_at.desc()).first()

