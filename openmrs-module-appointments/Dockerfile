# Stage 1: Build the OpenMRS Module
FROM maven:3-openjdk-8 AS builder
WORKDIR /app
COPY . .
RUN mvn clean install -DskipTests

# Stage 2: Create Custom Bahmni OpenMRS Image
ARG OPENMRS_IMAGE_TAG=latest
FROM bahmni/openmrs:${OPENMRS_IMAGE_TAG}

# Copy the built .omod file into the OpenMRS modules directory
COPY --from=builder /app/omod/target/appointments-2.2.0-SNAPSHOT.omod /var/lib/OpenMRS/modules/appointments.omod

# Change ownership to the openmrs user
RUN chown openmrs:openmrs /var/lib/OpenMRS/modules/appointments.omod
