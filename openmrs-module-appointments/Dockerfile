ARG OPENMRS_IMAGE_TAG=latest
FROM bahmni/openmrs:${OPENMRS_IMAGE_TAG}

# Copy the prebuilt .omod file directly into the OpenMRS modules directory (instant 1-second build)
COPY dist/appointments-2.2.0-SNAPSHOT.omod /var/lib/OpenMRS/modules/appointments.omod

# Change ownership to the openmrs user
RUN chown openmrs:openmrs /var/lib/OpenMRS/modules/appointments.omod
