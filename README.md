# ShuttleCompete

![Test Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen) ![License](https://img.shields.io/badge/license-MIT-blue.svg)

ShuttleCompete is a streamlined solution for managing badminton tournaments, tailored for tournament organizers, players, and umpires.

## Features
- ✓ Tournament Creation
- ✓ Player Registration
- ✓ Match Scheduling
- ✓ Score Tracking
- ✓ User Authentication
- ✓ Notifications
- ✓ Reporting and Analytics
- ✓ Profile Management
- ✓ Live Streaming Integration
- ✓ Social Sharing

## Quick Start

To get ShuttleCompete up and running quickly, execute the following commands:

```bash
# Clone the repository
git clone https://github.com/username/ShuttleCompete.git

# Navigate into the project directory
cd ShuttleCompete

# Start the application using Docker Compose
docker-compose up --build
```

## Prerequisites

| Tool            | Version    |
|-----------------|------------|
| Python          | 3.9+       |
| Docker          | 20.10+     |
| Docker Compose  | 1.29+      |
| Node.js         | 16+        |

## Docker Compose Setup

```yaml
version: '3.8'
services:
  app:
    build: .
    ports:
      - "8000:8000"
    env_file:
      - .env
    depends_on:
      - db
      - redis

  db:
    image: postgres:15
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: shuttlecompete
    volumes:
      - db_data:/var/lib/postgresql/data

  redis:
    image: redis:7
    ports:
      - "6379:6379"

volumes:
  db_data:
```

## API Usage Examples

To interact with the API, you can use the following `curl` commands:

```bash
# Register a new user
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "user1", "password": "pass123", "role": "player"}'

# Authenticate and receive JWT token
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "user1", "password": "pass123"}'
```

## Environment Variables

| Name            | Required | Default      | Description                         |
|-----------------|----------|--------------|-------------------------------------|
| `DB_HOST`       | Yes      | `localhost`  | Database host                       |
| `DB_PORT`       | Yes      | `5432`       | Database port                       |
| `REDIS_HOST`    | Yes      | `localhost`  | Redis host                          |
| `REDIS_PORT`    | Yes      | `6379`       | Redis port                          |
| `JWT_SECRET`    | Yes      |              | Secret key for JWT authentication   |

## Architecture Diagram

```mermaid
graph LR
    A[Frontend (Next.js)] -- REST API --> B[Backend (FastAPI)]
    B --> C[PostgreSQL]
    B --> D[Redis]
    B --> E[Docker Infrastructure]
```

## Tech Stack

| Area       | Technology                  |
|------------|-----------------------------|
| Backend    | Python, FastAPI, SQLAlchemy |
| Frontend   | Next.js, TypeScript         |
| Database   | PostgreSQL, Redis           |
| DevOps     | Docker, GitHub Actions      |

For more detailed documentation, please refer to the [docs](./docs) folder.