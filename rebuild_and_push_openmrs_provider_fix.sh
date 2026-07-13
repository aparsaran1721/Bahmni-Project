#!/bin/bash
set -e

echo "=========================================================="
echo "  Rebuilding Bahmni OpenMRS with Automatic Provider Sync  "
echo "=========================================================="

DOCKER_USER="aparsaran"

echo "Step 1: Building openmrs-module-appointments & Custom OpenMRS Image..."
cd "$(dirname "$0")/openmrs-module-appointments"
docker build -t "$DOCKER_USER/custom-bahmni-openmrs:latest" .
docker tag "$DOCKER_USER/custom-bahmni-openmrs:latest" bahmni/custom-bahmni-openmrs:latest

echo "Step 2: Pushing updated image to Docker Hub..."
docker push "$DOCKER_USER/custom-bahmni-openmrs:latest"

echo "=========================================================="
echo "  SUCCESS! Updated OpenMRS image built & pushed!          "
echo "  To deploy on server:                                    "
echo "    cd bahmni-standard && docker compose up -d openmrs    "
echo "=========================================================="
