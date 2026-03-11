# ShuttleCompete Architecture

## System Design

```mermaid
graph TD
    subgraph Frontend
        A[Next.js]
    end
    subgraph Backend
        B[FastAPI] --> D[PostgreSQL]
        B --> E[Redis]
    end
    subgraph Infrastructure
        F[Docker] --> B
        F --> A
    end

    A -->|API Calls| B
```

## Components

### Frontend
- **Framework**: Next.js
- **Language**: TypeScript
- **UI Library**: Tailwind CSS + shadcn/ui

### Backend
- **Framework**: FastAPI
- **Language**: Python
- **Libraries**: SQLAlchemy, Pydantic, Alembic, python-jose

### Database
- **Primary**: PostgreSQL 15
- **Cache**: Redis 7
- **Migrations**: Alembic

### Infrastructure
- **Containerization**: Docker
- **CI/CD**: GitHub Actions
- **Web Server**: Nginx

## Data Flow

1. **User Interaction**: Users interact with the frontend application built in Next.js.
2. **API Requests**: User actions trigger REST API requests to the backend.
3. **Data Processing**: Backend processes requests using FastAPI, interfacing with PostgreSQL for data storage and Redis for caching.
4. **Response Delivery**: Responses are sent back to the frontend for user display.