from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.rate_limit import rate_limit_middleware
from app.db.init_db import init_db
from app.db.session import SessionLocal
from app.routers import auth, reports, predict, zones, alerts, admin, health
from app.models.user import User, UserRole, Zone, ZoneLabel, Alert, AlertSeverity
from app.core.security import get_password_hash
import json

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rate limiting middleware
app.middleware("http")(rate_limit_middleware)

# Include routers
app.include_router(auth.router, prefix=settings.API_V1_STR)
app.include_router(reports.router, prefix=settings.API_V1_STR)
app.include_router(predict.router, prefix=settings.API_V1_STR)
app.include_router(zones.router, prefix=settings.API_V1_STR)
app.include_router(alerts.router, prefix=settings.API_V1_STR)
app.include_router(admin.router, prefix=settings.API_V1_STR)
app.include_router(health.router)


def seed_demo_data():
    """Seed demo data on startup."""
    db = SessionLocal()
    try:
        # Check if already seeded
        if db.query(User).count() > 0:
            return
        
        # Create admin user
        admin_user = User(
            email=settings.SEED_ADMIN_EMAIL,
            hashed_password=get_password_hash(settings.SEED_ADMIN_PASSWORD),
            role=UserRole.ADMIN
        )
        db.add(admin_user)
        
        # Create demo users
        demo_users = [
            User(
                email="worker@hydrodefensio.local",
                hashed_password=get_password_hash("worker123"),
                role=UserRole.WORKER
            ),
            User(
                email="public@hydrodefensio.local",
                hashed_password=get_password_hash("public123"),
                role=UserRole.PUBLIC
            ),
        ]
        db.add_all(demo_users)
        db.commit()
        
        # Create demo zones (North-Eastern India regions)
        demo_zones = [
            Zone(
                name="Assam - Guwahati",
                geojson={
                    "type": "Polygon",
                    "coordinates": [[
                        [91.65, 26.12],
                        [91.75, 26.12],
                        [91.75, 26.22],
                        [91.65, 26.22],
                        [91.65, 26.12]
                    ]]
                },
                label=ZoneLabel.GREEN,
                confidence=0.7
            ),
            Zone(
                name="Nagaland - Kohima",
                geojson={
                    "type": "Polygon",
                    "coordinates": [[
                        [94.08, 25.65],
                        [94.18, 25.65],
                        [94.18, 25.75],
                        [94.08, 25.75],
                        [94.08, 25.65]
                    ]]
                },
                label=ZoneLabel.YELLOW,
                confidence=0.6
            ),
            Zone(
                name="Manipur - Imphal",
                geojson={
                    "type": "Polygon",
                    "coordinates": [[
                        [93.90, 24.78],
                        [94.00, 24.78],
                        [94.00, 24.88],
                        [93.90, 24.88],
                        [93.90, 24.78]
                    ]]
                },
                label=ZoneLabel.GREEN,
                confidence=0.8
            ),
            Zone(
                name="Tripura - Agartala",
                geojson={
                    "type": "Polygon",
                    "coordinates": [[
                        [91.25, 23.78],
                        [91.35, 23.78],
                        [91.35, 23.88],
                        [91.25, 23.88],
                        [91.25, 23.78]
                    ]]
                },
                label=ZoneLabel.GREEN,
                confidence=0.75
            ),
            Zone(
                name="Meghalaya - Shillong",
                geojson={
                    "type": "Polygon",
                    "coordinates": [[
                        [91.88, 25.56],
                        [91.98, 25.56],
                        [91.98, 25.66],
                        [91.88, 25.66],
                        [91.88, 25.56]
                    ]]
                },
                label=ZoneLabel.YELLOW,
                confidence=0.65
            ),
        ]
        db.add_all(demo_zones)
        db.commit()
        
        # Create demo alerts
        demo_alerts = [
            Alert(
                title="Heavy Rainfall Alert",
                message="Heavy rainfall expected in Meghalaya region. Avoid untreated water sources.",
                zone_id=demo_zones[4].id,
                severity=AlertSeverity.MEDIUM
            ),
            Alert(
                title="Water Quality Monitoring",
                message="Regular water quality checks ongoing in Nagaland region.",
                zone_id=demo_zones[1].id,
                severity=AlertSeverity.LOW
            ),
        ]
        db.add_all(demo_alerts)
        db.commit()
        
        print("Demo data seeded successfully")
    except Exception as e:
        print(f"Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()


@app.on_event("startup")
async def startup_event():
    """Initialize database and seed demo data."""
    init_db()
    seed_demo_data()


@app.get("/")
def root():
    """Root endpoint."""
    return {
        "message": "HydroDefensio API",
        "version": settings.VERSION,
        "docs": "/docs"
    }

