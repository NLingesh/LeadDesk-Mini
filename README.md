# LeadDesk Mini

A production-oriented lead-capture and pipeline workspace built for the Digital Heroes Full Stack Development Internship Qualification Task.

## Installation

### Backend

```bash
cd backend
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload
```

The API starts at `http://localhost:8000`; Swagger documentation is available at `/docs`.

### Frontend

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Open `http://localhost:5173`. The initial local administrator credentials are set in `backend/.env` (`ADMIN_EMAIL` and `ADMIN_PASSWORD`). Change both before deployment.

### Docker

Copy `backend/.env.example` to `backend/.env`, set a secure `SECRET_KEY`, then run:

```bash
docker compose up --build
```

## Folder Structure

```text
frontend/       React 19/Vite application
  src/components Reusable presentational components
  src/pages      Landing, authentication, and dashboard pages
  src/services   Typed API access layer
  src/context    Authentication state
backend/        FastAPI application
  app/core       Configuration, database, security
  app/models     SQLAlchemy persistence models
  app/schemas    Pydantic request/response contracts
  app/routers    HTTP endpoints
  app/services   Application services
  tests          API integration tests
```

## Architecture

The frontend separates route-level views, reusable UI, state, and API services. The backend uses a layered FastAPI design: routers validate and coordinate requests, schemas define boundaries, models persist data, and core modules own configuration, database setup, and JWT/password security. This keeps HTTP concerns separate from business and persistence concerns.

## API Documentation

| Method | Endpoint | Auth | Purpose |
| --- | --- | --- | --- |
| GET | `/health` | No | Service health check |
| POST | `/api/login` | No | Get JWT access token |
| POST | `/api/leads` | No | Submit a lead from the public form |
| GET | `/api/leads` | Bearer JWT | List leads; supports `search`, `status`, `limit`, `offset` |
| PATCH | `/api/leads/{id}` | Bearer JWT | Update a lead status |

Use `Authorization: Bearer <access_token>` for protected endpoints. Interactive OpenAPI docs are exposed at `/docs`.

## Authentication

Passwords are stored using bcrypt through Passlib. Login verifies credentials and issues a signed, expiring HS256 JWT. The dashboard stores the token locally and Axios adds it to protected requests. The server independently verifies the token and admin account for every protected request.

## Database

SQLite is used by default for a zero-configuration development setup. SQLAlchemy supports moving to PostgreSQL for production by setting `DATABASE_URL` to a PostgreSQL connection string and adding the appropriate driver. Database tables are initialized at application startup; a configurable initial admin is created only if it does not already exist.

## Testing

```bash
cd backend
pytest
```

The integration suite covers health checks, authentication success/failure, public lead validation/creation, protected lead access, and status updates.

## Deployment

### Vercel (frontend)

Import the repository, set the root directory to `frontend`, and configure `VITE_API_URL` to the public Railway backend URL. Vite’s standard build command is already defined.

### Railway (backend)

Set the root directory to `backend`. Railway will use the included `Dockerfile`, or run `uvicorn main:app --host 0.0.0.0 --port $PORT`. Set `ENVIRONMENT=production`, a long random `SECRET_KEY`, `CORS_ORIGINS` to your Vercel URL, and secure admin credentials. Use a managed PostgreSQL database for persistent production data.

## Future Improvements

- PostgreSQL migrations with Alembic
- Role-based access control and password reset flow
- Pagination controls and lead activity timeline
- Email notifications and CRM integrations
- Audit logs, rate limiting, observability, and CI/CD
