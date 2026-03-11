# Development Guide

This document provides instructions for setting up a local development environment, running tests, and understanding the code structure.

## Local Development Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/username/ShuttleCompete.git
   cd ShuttleCompete
   ```

2. **Set Up Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Database Migrations**:
   ```bash
   alembic upgrade head
   ```

5. **Start the Application**:
   ```bash
   uvicorn app.main:app --reload
   ```

## Running Tests

To run tests, execute:
```bash
pytest
```

## Code Structure

- **`app/`**: Contains the FastAPI application code.
- **`frontend/`**: Contains the Next.js frontend application.
- **`migrations/`**: Database migration scripts.

## Contributing Guide

- Fork the repository and create your branch from `main`.
- Ensure your code adheres to the project's coding style and passes tests.
- Open a Pull Request with a detailed description.