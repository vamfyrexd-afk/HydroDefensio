from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    API_V1_STR: str = "/api"
    PROJECT_NAME: str = "HydroDefensio"
    VERSION: str = "1.0.0"
    
    # Database
    DATABASE_URL: str = "sqlite:///./hydro.sqlite3"
    
    # Security
    JWT_SECRET: str = "change_me"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 90
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:5173"]
    
    # Seed data
    SEED_ADMIN_EMAIL: str = "admin@hydrodefensio.local"
    SEED_ADMIN_PASSWORD: str = "admin123"
    
    # Weather API (placeholder)
    WEATHER_API_KEY: str = "dummy_value"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

