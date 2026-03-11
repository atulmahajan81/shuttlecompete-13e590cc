# Deployment Guide

This document covers the steps for deploying ShuttleCompete using Docker, configuring environment variables, and scaling the application.

## Docker Deployment

1. **Build and Run Containers**:
   ```bash
   docker-compose up --build
   ```

2. **Environment Variables**:
   Ensure the following environment variables are set in your `.env` file:

   | Name          | Description                       |
   |---------------|-----------------------------------|
   | `DB_HOST`     | Database host                     |
   | `DB_PORT`     | Database port                     |
   | `REDIS_HOST`  | Redis host                        |
   | `REDIS_PORT`  | Redis port                        |
   | `JWT_SECRET`  | Secret key for JWT authentication |

## Scaling

- **Docker**: Adjust the `docker-compose.yml` to scale services.
- **Load Balancing**: Use Nginx or another load balancer to distribute traffic.

## Monitoring

- **Docker Logs**: Monitor logs with `docker-compose logs -f`.
- **Metrics**: Integrate with monitoring tools like Prometheus or Grafana.