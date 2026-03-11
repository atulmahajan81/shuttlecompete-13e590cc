# Database Guide

This document provides an overview of the database schema, entity relationships, and migration guide.

## Schema Overview

The primary database used is PostgreSQL 15, with Redis 7 for caching.

### Entities

- **Users**: Stores user information.
- **Tournaments**: Stores tournament details.
- **Matches**: Stores match schedules and results.

## Entity Relationships

- A **User** can have multiple **Tournaments**.
- A **Tournament** can have multiple **Matches**.

## Migration Guide

ShuttleCompete uses Alembic for database migrations.

1. **Create a Migration**:
   ```bash
   alembic revision --autogenerate -m "Migration message"
   ```

2. **Apply Migrations**:
   ```bash
   alembic upgrade head
   ```