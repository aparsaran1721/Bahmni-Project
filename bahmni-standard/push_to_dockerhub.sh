#!/bin/bash

# Exit on any error
set -e

echo "============================================="
echo "  Bahmni Private Registry Push Script"
echo "============================================="

DOCKER_USER="aparsaran"

echo "Step 1: Logging into Docker Hub as $DOCKER_USER"
echo "Please enter your Docker Hub password when prompted:"
docker login -u "$DOCKER_USER"

echo ""
echo "Step 2: Finding all Bahmni images on this machine..."
# Find all images that start with 'bahmni/'
IMAGES=$(docker images --format "{{.Repository}}:{{.Tag}}" | grep "^bahmni/")

echo "Found the following images to push:"
echo "$IMAGES"
echo ""

for img in $IMAGES; do
    # Strip the 'bahmni/' prefix and replace it with 'aparsaran/'
    NEW_IMAGE="$DOCKER_USER/${img#bahmni/}"
    
    echo "----------------------------------------"
    echo "Tagging: $img -> $NEW_IMAGE"
    docker tag "$img" "$NEW_IMAGE"
    
    echo "Pushing: $NEW_IMAGE"
    docker push "$NEW_IMAGE"
done

echo "----------------------------------------"
echo "Step 3: Pushing our Custom Built OpenMRS Image"
echo "Tagging: custom-bahmni-openmrs:latest -> $DOCKER_USER/custom-bahmni-openmrs:latest"
docker tag custom-bahmni-openmrs:latest "$DOCKER_USER"/custom-bahmni-openmrs:latest
docker push "$DOCKER_USER"/custom-bahmni-openmrs:latest

echo "============================================="
echo "  SUCCESS! All images pushed to Docker Hub!"
echo "============================================="
