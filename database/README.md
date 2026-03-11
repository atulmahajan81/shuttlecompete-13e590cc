# ShuttleCompete Database

## Database Schema

The database schema for ShuttleCompete is designed to store user information, tournament details, match schedules, and scores. Each table is as follows:

### Users
- Stores user information and authentication details.
- Fields: `id`, `username`, `password_hash`, `role`, `created_at`, `updated_at`.

### Tournaments
- Holds details of tournaments.
- Fields: `id`, `name`, `date`, `location`, `created_at`, `updated_at`.

### Matches
- Details of each match within tournaments.
- Fields: `id`, `tournament_id`, `players`, `scheduled_time`, `created_at`, `updated_at`.

### Scores
- Records the scores of matches.
- Fields: `id`, `match_id`, `score_details`, `created_at`, `updated_at`.

## Setup Instructions

1. **Install PostgreSQL**: Ensure you have PostgreSQL installed.

2. **Create Database**: Create the `shuttlecompete` database:
   ```sql
   CREATE DATABASE shuttlecompete;
   ```

3. **Enable Extensions**: Enable the necessary extensions:
   ```sql
   CREATE EXTENSION IF NOT EXISTS "pgcrypto";
   ```

4. **Run Migrations**: Use Alembic to run the migrations and create the schema:
   ```bash
   alembic upgrade head
   ```

5. **Seed Data**: Populate the database with initial data:
   ```bash
   python database/seeds/seed_data.py
   # or
   psql -d shuttlecompete -f database/seeds/seed_data.sql
   ```

## Schema Diagram

```
+-------------+    +--------------+    +---------+
| users       |    | tournaments  |    | matches |
+-------------+    +--------------+    +---------+
| id          |--< | id           |--< | id      |
| username    |    | name         |    | players |
| password    |    | date         |    | time    |
| role        |    | location     |    +---------+
+-------------+    +--------------+

```

## Contributing

If you wish to contribute, please follow the guidelines for submitting pull requests and issues.

## License

ShuttleCompete is released under the MIT License.