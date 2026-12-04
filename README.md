
# Module 14: Complete BREAD Functionality

**Student:** Md Navidul Islam  
**Course:** IS601 – Python for Web API Development  
**Institution:** New Jersey Institute of Technology (NJIT)

## Project Overview

This project implements a FastAPI calculator application with complete BREAD (Browse, Read, Edit, Add, Delete) functionality, JWT authentication, PostgreSQL persistence, client-side validation, and automated testing.

## Features

- User registration and login with JWT authentication.
- Browse, read, edit, add, and delete calculations.
- Addition, subtraction, multiplication, and division.
- User-specific calculation history.
- Client-side and server-side input validation.
- Division-by-zero prevention.
- Database rollback for invalid calculation updates.
- Authorization and ownership verification.
- Automated unit, integration, and Playwright tests.
- GitHub Actions CI/CD pipeline.
- Docker containerization.

## Technologies Used

- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT
- HTML, JavaScript, and Jinja2
- Pytest
- Playwright
- Docker and Docker Compose
- GitHub Actions

## BREAD API Endpoints

| Operation | Method | Endpoint |
|-----------|--------|----------|
| Browse | GET | /calculations |
| Read | GET | /calculations/{id} |
| Edit | PUT | /calculations/{id} |
| Add | POST | /calculations |
| Delete | DELETE | /calculations/{id} |

All calculation endpoints require authentication. Users can only access and modify their own calculations.

## Prerequisites

- Git
- Python 3.12
- Docker Desktop
- Docker Compose

Python 3.12 is recommended for compatibility with the project's aioredis dependency.

## Installation

Clone the repository:

```bash
git clone https://github.com/islamnavid/module14_is601.git
cd module14_is601
```

Create and activate a virtual environment:

```bash
python3.12 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Install the Playwright Chromium browser:

```bash
python -m playwright install chromium
```

## Running the Application

Start Docker Desktop and execute:

```bash
docker compose up --build -d
```

Verify the containers:

```bash
docker compose ps
```

Access the application:

- Homepage: http://localhost:8000
- Registration: http://localhost:8000/register
- Login: http://localhost:8000/login
- Dashboard: http://localhost:8000/dashboard
- Swagger API documentation: http://localhost:8000/docs
- Health endpoint: http://localhost:8000/health
- pgAdmin: http://localhost:5050

To stop the application:

```bash
docker compose down
```

## Running Automated Tests

Ensure the PostgreSQL container is running.

Configure the dedicated test database:

```bash
export DATABASE_URL="postgresql://postgres:postgres@localhost:5432/fastapi_test_db"
```

Run all tests:

```bash
python -m pytest tests/ -v --no-cov
```

Run unit tests:

```bash
python -m pytest tests/unit/ -v
```

Run integration tests:

```bash
python -m pytest tests/integration/ -v
```

Run end-to-end tests:

```bash
python -m pytest tests/e2e/ -v
```

Run the Module 14 Playwright tests:

```bash
python -m pytest tests/e2e/test_bread_playwright.py -v --no-cov
```

Always use the dedicated test database because the test fixtures create and drop database tables.

## Local Test Results

| Metric | Result |
|--------|--------|
| Total tests collected | 121 |
| Passed | 120 |
| Failed | 0 |
| Skipped | 1 |
| New Module 14 tests passed | 21 |

The skipped test is an existing optional bulk operations test.

## Playwright Test Coverage

The Module 14 test suite verifies:

- Complete BREAD workflow.
- All four arithmetic operations.
- Invalid numeric inputs.
- Division-by-zero prevention.
- Invalid calculation updates.
- Database rollback.
- Invalid API requests.
- Missing and invalid calculation IDs.
- Unauthorized access.
- Calculation ownership and user isolation.

## CI/CD Pipeline

The GitHub Actions workflow is configured to perform:

1. Automated testing.
2. Docker image build and security scanning.
3. Docker Hub deployment.

The workflow supports automatic execution on pushes and pull requests to the main branch, as well as manual execution.

## Docker Hub

Docker Hub repository:

https://hub.docker.com/r/navidislam/module14_is601

After successful image deployment, the image can be downloaded using:

```bash
docker pull navidislam/module14_is601:latest
```

## Project Links

- GitHub: https://github.com/islamnavid/module14_is601
- GitHub Actions: https://github.com/islamnavid/module14_is601/actions
- Docker Hub: https://hub.docker.com/r/navidislam/module14_is601

## Acknowledgments

This project builds upon the starter repository provided for the IS601 course at NJIT and extends it with improved validation, error handling, and automated BREAD testing.
