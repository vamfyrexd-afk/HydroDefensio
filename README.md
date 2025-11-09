# HydroDefensio

**Smart Water-Borne Disease Early Alert System for North-Eastern India**

HydroDefensio is a full-stack application that provides real-time monitoring and early warning alerts for water-borne diseases in North-Eastern India. The system combines symptom reporting, environmental data analysis, and ML-based risk scoring to identify high-risk zones and generate alerts.

## Features

- **Real-time Zone Mapping**: Interactive map with color-coded risk zones (RED/YELLOW/GREEN)
- **Symptom Checker**: Submit symptom reports with environmental data for risk assessment
- **ML Risk Scoring**: Deterministic logistic-style risk scorer with thresholds
- **Alert System**: Automated alerts based on zone risk levels
- **Admin Dashboard**: Analytics and KPI tracking
- **Multilingual Support**: English, Hindi, Bengali, Tamil, Assamese
- **PWA Support**: Offline-capable with IndexedDB queue for report submission
- **Dark/Light Theme**: Persistent theme preference
- **Authentication**: JWT-based auth with role-based access control

## Architecture

### Backend
- **Framework**: FastAPI + SQLAlchemy + SQLite
- **Authentication**: JWT (OAuth2 Password Bearer)
- **ML Scorer**: Deterministic risk scoring (hot-swappable with sklearn)
- **Database**: SQLite (file-based, easy to migrate to PostgreSQL)
- **Migrations**: Alembic

### Frontend
- **Framework**: React 18 + Vite + TypeScript
- **State Management**: Redux Toolkit
- **Routing**: React Router v6
- **Maps**: Leaflet + React-Leaflet
- **Charts**: Recharts
- **Styling**: Tailwind CSS
- **i18n**: react-i18next
- **PWA**: Vite PWA plugin + IndexedDB

### Deployment
- **Docker**: Multi-stage builds for backend and frontend
- **Nginx**: Reverse proxy for API and static file serving
- **docker-compose**: Orchestrates all services

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 20+
- Docker & Docker Compose (optional)

### Local Development

#### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend will be available at `http://localhost:8000`
API docs at `http://localhost:8000/docs`

#### Frontend

```bash
cd frontend
npm install  # or pnpm install
npm run dev  # or pnpm dev
```

Frontend will be available at `http://localhost:5173`

### Docker Deployment

```bash
cd deploy
cp .env.example .env
# Edit .env with your configuration
docker compose up --build
```

The application will be available at `http://localhost` (port 80)

## Environment Variables

See `deploy/.env.example` for all available environment variables:

- `JWT_SECRET`: Secret key for JWT tokens (change in production!)
- `DATABASE_URL`: Database connection string
- `BACKEND_CORS_ORIGINS`: Allowed CORS origins
- `SEED_ADMIN_EMAIL`: Admin email for seed data
- `SEED_ADMIN_PASSWORD`: Admin password for seed data
- `VITE_API_BASE`: Frontend API base URL

## Default Credentials

After running the seed script, you can login with:

- **Admin**: `admin@hydrodefensio.local` / `admin123`
- **Worker**: `worker@hydrodefensio.local` / `worker123`
- **Public**: `public@hydrodefensio.local` / `public123`

## API Endpoints

- `POST /api/auth/signup` - Create user account
- `POST /api/auth/login` - Authenticate user
- `GET /api/auth/me` - Get current user info
- `POST /api/reports` - Submit symptom report
- `GET /api/reports` - List reports
- `POST /api/predict` - Predict risk score
- `GET /api/zones` - Get zones (GeoJSON)
- `GET /api/alerts` - List alerts
- `POST /api/alerts` - Create alert (admin only)
- `GET /api/admin/dashboard` - Admin dashboard KPIs
- `GET /health` - Health check

## Testing

```bash
# Backend tests
cd backend
pytest tests/ -v

# Frontend (manual testing)
cd frontend
npm run build
```

## Project Structure

```
hydrodefensio/
├── backend/
│   ├── app/
│   │   ├── core/          # Config, security, dependencies
│   │   ├── models/        # SQLAlchemy models
│   │   ├── schemas/       # Pydantic schemas
│   │   ├── routers/       # API routes
│   │   ├── services/      # Business logic
│   │   ├── ml/            # Risk scorer
│   │   └── db/            # Database setup
│   ├── tests/             # Test files
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── app/           # Redux store, routes
│   │   ├── features/      # Feature slices
│   │   ├── pages/         # Page components
│   │   ├── components/    # Shared components
│   │   ├── lib/           # API client, DB utils
│   │   └── i18n/          # Translations
│   └── package.json
└── deploy/
    ├── docker-compose.yml
    └── nginx/
        └── default.conf
```

## ML Risk Scorer

The system uses a deterministic logistic-style risk scorer that considers:

**Symptoms** (weighted):
- Fever: 0.9
- Diarrhea: 1.2
- Jaundice: 1.1
- Vomiting: 0.8
- Stomach Pain: 0.5

**Environmental Factors**:
- pH deviation from optimal range (6.5-8.5)
- Turbidity level
- Bacteria index
- Rainfall amount
- Temperature range

**Risk Labels**:
- RED: Risk score ≥ 0.7
- YELLOW: Risk score 0.4 - 0.69
- GREEN: Risk score < 0.4

The scorer includes a sklearn stub for future hot-swapping.

## Zone Update Logic

Zones are automatically updated based on recent reports (last 7 days):
- Aggregates risk scores per zone
- Applies hysteresis to prevent flapping
- Updates confidence based on sample size
- Triggers alerts when thresholds are crossed

## License

Proprietary - All rights reserved

## Credits

© 2025 HydroDefensio™ — Designed and Developed by

- **Akshat Chitransh** — Lead Developer
- **Mohd. Faris** — Assistant Developer
- **Aqsa Khan** — UX/UI Designer

## Support

For issues and questions, please open an issue on the repository.

