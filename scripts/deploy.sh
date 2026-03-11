#!/bin/bash

# Pull the latest images
docker-compose pull

# Build and restart the services
docker-compose up -d --build

# Run database migrations
./scripts/migrate.sh