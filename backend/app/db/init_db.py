from sqlalchemy import create_engine
from app.core.config import settings
from app.db.session import Base
from app.models.user import User, Report, Zone, Alert, WeatherIngest

engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
)


def init_db():
    Base.metadata.create_all(bind=engine)

