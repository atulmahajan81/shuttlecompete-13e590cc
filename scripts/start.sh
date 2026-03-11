#!/bin/bash

# Check prerequisites
if ! command -v docker-compose &> /dev/null; then
    echo "docker-compose could not be found"
    exit
fi

# Start services
docker-compose up