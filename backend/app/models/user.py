from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Float, JSON, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.session import Base
import enum


class UserRole(str, enum.Enum):
    PUBLIC = "PUBLIC"
    WORKER = "WORKER"
    ADMIN = "ADMIN"


class ZoneLabel(str, enum.Enum):
    RED = "RED"
    YELLOW = "YELLOW"
    GREEN = "GREEN"


class AlertSeverity(str, enum.Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(SQLEnum(UserRole), default=UserRole.PUBLIC, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Report(Base):
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    geo_lat = Column(Float, nullable=False)
    geo_lng = Column(Float, nullable=False)
    symptoms = Column(JSON, nullable=False)  # {"fever": true, "diarrhea": false, ...}
    env = Column(JSON, nullable=False)  # {"pH": 7.2, "turbidity": 0.5, ...}
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Zone(Base):
    __tablename__ = "zones"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    geojson = Column(JSON, nullable=False)  # GeoJSON geometry
    label = Column(SQLEnum(ZoneLabel), default=ZoneLabel.GREEN, nullable=False)
    confidence = Column(Float, default=0.5, nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class Alert(Base):
    __tablename__ = "alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    message = Column(Text, nullable=False)
    zone_id = Column(Integer, ForeignKey("zones.id"), nullable=True)
    severity = Column(SQLEnum(AlertSeverity), default=AlertSeverity.MEDIUM, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class WeatherIngest(Base):
    __tablename__ = "weather_ingests"
    
    id = Column(Integer, primary_key=True, index=True)
    zone_id = Column(Integer, ForeignKey("zones.id"), nullable=False)
    rainfall_mm = Column(Float, nullable=False)
    temperature_c = Column(Float, nullable=False)
    captured_at = Column(DateTime(timezone=True), server_default=func.now())

