# IS601 Final Project - Advanced Calculator

**Student:** Md Navidul Islam
**Course:** IS601 - Python for Web API Development
**Institution:** New Jersey Institute of Technology
**Semester:** Fall 2026

## Project Overview

This project extends the Module 14 calculator application
with exponentiation and modulus operations while preserving
complete BREAD functionality (Browse, Read, Edit, Add, Delete).

The application uses FastAPI, PostgreSQL, SQLAlchemy,
Pydantic, JWT authentication, and a browser-based interface.

## Features

- User registration and login
- JWT-based authentication
- Secure password hashing
- User-specific calculation history
- Complete BREAD functionality
- Real-time calculation previews
- Frontend and backend input validation
- Automated unit, integration, and end-to-end testing
- Docker containerization
- GitHub Actions CI/CD

## Supported Calculations

| Operation | Example | Result |
|---|---|---|
| Addition | 10 + 5 | 15 |
| Subtraction | 20 - 5 | 15 |
| Multiplication | 5 * 4 | 20 |
| Division | 20 / 4 | 5 |
| Exponentiation | 2 ^ 3 | 8 |
| Modulus | 10 % 3 | 1 |

## New Features

### Exponentiation

Raises a base to a specified power. Supports positive,
negative, and fractional exponents where mathematically valid.

### Modulus

Calculates the remainder after division and supports
positive, negative, and decimal operands.

Both new operations require exactly two numbers.
Invalid operations, modulus by zero, and unsupported
numeric results are rejected.

The dashboard, calculation details page, and edit page
support both new operations.

## Technology Stack

- Python 3.12
- FastAPI
- PostgreSQL 17
- SQLAlchemy
- Pydantic
- JWT and bcrypt
- HTML, CSS, JavaScript, and Jinja2
- Pytest and Playwright
- Docker and Docker Compose
- GitHub Actions

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/islamnavid/final_project_is601.git
cd final_project_is601
```

Build and start the application:

```bash
docker compose up --build -d
```

Access the application:

- Application: http://localhost:8000
- API documentation: http://localhost:8000/docs
- Health endpoint: http://localhost:8000/health
- pgAdmin: http://localhost:5050

Register an account, log in, and start creating calculations.

Stop the application:

```bash
docker compose down
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /auth/register | Register a user |
| POST | /auth/login | Authenticate a user |
| GET | /calculations | Browse calculations |
| GET | /calculations/{id} | Read a calculation |
| POST | /calculations | Add a calculation |
| PUT | /calculations/{id} | Edit a calculation |
| DELETE | /calculations/{id} | Delete a calculation |
| GET | /health | Application health check |

Calculation endpoints require authentication.

## Running Tests

Create a Python virtual environment:

```bash
python3.12 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Stop the web service to avoid port conflicts and start PostgreSQL:

```bash
docker compose stop web
docker compose up -d db
```

Configure the dedicated test database:

```bash
export DATABASE_URL="postgresql://postgres:postgres@localhost:5432/fastapi_test_db"
export TEST_DATABASE_URL="$DATABASE_URL"
```

Run individual test suites:

```bash
python -m pytest tests/unit -v
python -m pytest tests/integration -v --run-slow
python -m pytest tests/e2e -v
```

Run the complete test suite:

```bash
python -m pytest -q --run-slow
```

Always use the dedicated test database because the test
fixtures recreate database tables.

## Local Testing Results

| Test Category | Passed |
|---|---:|
| Unit tests | 40 |
| Integration tests | 81 |
| End-to-end tests | 41 |
| Total | 162 |

All 162 tests passed during local verification.

The final project introduces 41 additional automated tests
covering successful operations, invalid inputs, mathematical
edge cases, and browser-based interactions.

## Security

- JWT-based authentication
- bcrypt password hashing
- User-specific authorization
- Input validation
- Protected calculation endpoints
- GitHub Actions secrets for Docker Hub credentials

Docker Compose credentials are intended for local development.
Production deployments must use strong, private credentials
and a secure JWT signing key.

## Database Design

The existing calculation model uses SQLAlchemy polymorphic
inheritance. Exponentiation and modulus extend this design
without requiring changes to the existing database columns.

No additional database migration is required for these features.

## CI/CD

GitHub Actions is configured to run automated tests,
perform security scanning, build Docker images, and publish
the application to Docker Hub.

## Docker Hub

https://hub.docker.com/r/navidislam/final_project_is601

## GitHub Repository

https://github.com/islamnavid/final_project_is601

## Reflection

See [REFLECTION.md](REFLECTION.md) for the project reflection,
implementation decisions, challenges, and lessons learned.
