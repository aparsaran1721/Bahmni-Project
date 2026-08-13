# Bahmni Hospital Management System — Bug Fix & Deployment Guide

> **Branch:** `bahmni-fix`
> **Project:** Saran Ashram Hospital — End-to-End Digital Transformation
> **Stack:** Bahmni EMR · OpenMRS · Odoo 16 ERP · Docker · AtomFeed · Java · Python · AWS EC2 · GCP
> **Status:** ✅ All Issues Resolved & Deployed on `35.200.160.6`

---

## 📋 Overview

This branch documents every real technical error faced and resolved while deploying the **Bahmni open-source healthcare framework** for Saran Ashram Hospital. The deployment digitized the end-to-end clinical and administrative workflow for **100+ daily OPD patients**.

All errors below are real — discovered during actual deployment across AWS EC2 and GCP servers.

---

## 🐛 All Errors Faced & Fixes Applied

---

## 🐳 Section 1: Docker & Container Errors

---

### ❌ Error 1 — `invalid reference format` in Dockerfile (ARG in FROM)

**What Happened:**
Docker build failed with `invalid reference format` error.

**Root Cause:**
The `Dockerfile` used `ARG OPENMRS_IMAGE_TAG` before `FROM ${OPENMRS_IMAGE_TAG}` in a multi-stage build. The legacy Docker builder on the AWS EC2 instance could not resolve `ARG` variables inside `FROM` statements.

**Fix:**
Hardcoded the image tag directly in the Dockerfile:
```dockerfile
# ❌ Before
ARG OPENMRS_IMAGE_TAG
FROM ${OPENMRS_IMAGE_TAG}

# ✅ After
FROM bahmni/openmrs:1.1.2
```

---

### ❌ Error 2 — Invalid `chown` Instruction in Dockerfile

**What Happened:**
Docker build final stage failed because of an invalid `chown` instruction.

**Root Cause:**
A `chown` command was placed incorrectly inside the Dockerfile, causing the final build stage to crash.

**Fix:**
Removed the invalid `chown` instruction from the Dockerfile entirely.

---

### ❌ Error 3 — `docker buildx` Not Found / Permission Denied

**What Happened:**
```
docker: 'buildx' is not a docker command.
```

**Root Cause:**
Docker Buildx binary path was not correctly configured, or the executable permission bit was not set on the AWS EC2 instance.

**Fix:**
```bash
mkdir -p ~/.docker/cli-plugins
mv /usr/local/lib/docker/cli-plugins/docker-buildx ~/.docker/cli-plugins/
chmod +x ~/.docker/cli-plugins/docker-buildx
```
Later bypassed entirely by using classic `docker build` instead of `docker buildx`.

---

### ❌ Error 4 — Docker Build Taking 19–20 Minutes Every Time (Maven Cache Issue)

**What Happened:**
Every `docker build` triggered a full Maven dependency re-download, taking 19–20 minutes per build. `mavenrepo.openmrs.org` was downloading at kB/s speeds.

**Root Cause:**
`COPY . .` in the Dockerfile invalidated the Docker layer cache whenever any file changed, forcing Maven to re-download all dependencies from scratch every single build.

**Fix:**
Pre-compiled `appointments-2.2.0-SNAPSHOT.omod` once locally and committed it to the repository at `dist/`. Updated the Dockerfile to directly `COPY` the pre-built `.omod`:
```dockerfile
# ✅ Directly inject pre-built .omod — build time: 1 second
COPY dist/appointments-2.2.0-SNAPSHOT.omod /openmrs/data/modules/
```
**Result:** Build time reduced from **19 minutes → 1 second** ✅

---

### ❌ Error 5 — `no configuration file provided: not found`

**What Happened:**
```
docker compose up -d odoo-connect: no configuration file provided: not found
```

**Root Cause:**
The command was run from the wrong directory — not from the folder containing `docker-compose.yml`.

**Fix:**
```bash
cd ~/sah-work/bahmni-standard
docker compose up -d
```

---

### ❌ Error 6 — `push access denied` When Pushing to Docker Hub

**What Happened:**
```
push access denied, repository does not exist or may require authorization:
insufficient_scope: authorization failed
```

**Root Cause:**
The Docker image was tagged for a repository the user didn't have write access to, or Docker Hub login was missing.

**Fix:**
Re-tagged images with correct prefix and logged into Docker Hub:
```bash
docker tag custom-bahmni-openmrs:latest aparsaran/custom-bahmni-openmrs:latest
docker login
docker push aparsaran/custom-bahmni-openmrs:latest
```

---

### ❌ Error 7 — `docker: command not found` Inside the Container

**What Happened:**
Tried to run `docker restart` but got:
```
bash: docker: command not found
```

**Root Cause:**
The user was inside the Docker container's bash shell (`bash-4.2#`), not on the host machine. Docker CLI is not available inside containers.

**Fix:**
```bash
exit  # Exit the container first
docker restart bahmni-standard-openmrs-1  # Then run on the host
```

---

## ☕ Section 2: Maven / Java Build Errors

---

### ❌ Error 11 — `openerp-client-1.1.0-SNAPSHOT.jar` Not Found in Multi-Stage Docker Build

**What Happened:**
```
failed to compute cache key: "/app/openerp-client/target/openerp-client-1.1.0-SNAPSHOT.jar": not found
```

**Root Cause:**
The Dockerfile's `COPY --from=builder` referenced a hardcoded JAR filename that didn't match what Maven actually produced (SNAPSHOT names can vary).

**Fix:**
Changed the Dockerfile to copy the entire `target/` folder and use a dynamic `find`:
```dockerfile
# ❌ Before
COPY --from=builder /app/openerp-client/target/openerp-client-1.1.0-SNAPSHOT.jar /app/

# ✅ After
COPY --from=builder /app/openerp-client/target/ /tmp/target/
RUN find /tmp/target -name "openerp-client-*.jar" -exec cp {} /app/openerp-client.jar \;
```

---

## 🏥 Section 4: OpenMRS / Bahmni Errors

---

### ❌ Error 12 — `Access denied for user 'root'@'localhost'` (MySQL)

**What Happened:**
```
ERROR 1045 (28000): Access denied for user 'root'@'localhost' (using password: YES)
```

**Root Cause:**
Wrong MySQL root password was used, or the environment variable wasn't being read correctly.

**Fix:**
Used the correct password from the Docker environment:
```bash
# Inside the OpenMRS DB container
mysql -u root -p$MYSQL_ROOT_PASSWORD openmrs
```

---

### ❌ Error 13 — Clinical App Crash: Translation File Missing

**What Happened:**
```
org.openmrs.api.APIException: Unable to find translation file for History and Examination_v1
```
The Clinical app showed: *"There was an unexpected issue on the server. Please try again."*

**Root Cause:**
A clinical form ("History and Examination") was published in Form Builder, but its corresponding translation JSON file was missing from the expected path inside the Docker volume.

**Fix:**
```bash
# Inside the OpenMRS container
echo "{}" > "/home/bahmni/clinical_forms/translations/History and Examination_v1.json"
```

---

### ❌ Error 14 — Custom OpenMRS Image Not Reflecting Changes

**What Happened:**
After building a custom OpenMRS Docker image, the running container still used the old upstream image.

**Root Cause:**
The `docker-compose.yml` still referenced the original `bahmni/openmrs:1.1.2` image tag instead of the custom-built one.

**Fix:**
Updated `docker-compose.yml`:
```yaml
# ❌ Before
image: bahmni/openmrs:${OPENMRS_IMAGE_TAG}

# ✅ After
image: aparsaran/custom-bahmni-openmrs:latest
```
Then forced container recreation:
```bash
docker compose up -d --force-recreate openmrs
```

---

## 🔗 Section 5: AtomFeed / Odoo-Connect Sync Errors

---

### ❌ Error 15 — `NullPointerException` in `openerp-atomfeed-service` (Drug Order Sync Broken)

**What Happened:**
The `odoo-connect` service threw a `NullPointerException` when processing drug orders from OpenMRS. No drug orders/prescriptions were syncing to Odoo.

**Root Cause:**
A bug in the `openerp-client` module — a null reference was accessed when processing the AtomFeed drug order event (missing null check on session/connection object).

**Fix:**
Built a custom patched Docker image:
1. Fixed the bug in `openerp-client` source code
2. Compiled the fixed JAR using Maven
3. Extracted the official WAR from `bahmni/odoo-connect:latest`
4. Replaced the old `openerp-client-*.jar` inside the WAR with the fixed JAR
5. Repacked and injected the patched WAR via `docker cp`
6. Restarted `bahmni-standard-odoo-connect-1`

---

### ❌ Error 16 — Drug Order Events Not Publishing (AtomFeed Silent)

**What Happened:**
Drug orders created in OpenMRS were not appearing in the AtomFeed events table — Odoo never received any notifications.

**Root Cause:**
The `bahmni.drugorder.event.enabled` property was not set to `true` in OpenMRS runtime properties. The event publisher was completely inactive.

**Fix:**
```bash
# Inside the OpenMRS container
echo "bahmni.drugorder.event.enabled=true" >> /openmrs/data/openmrs-runtime.properties
docker restart bahmni-standard-openmrs-1
```

---

## 💊 Section 6: Odoo ERP Errors

---

### ❌ Error 17 — Odoo Permission Denied on Filestore Directory

**What Happened:**
The Odoo container failed to start or write files:
```
Permission denied: '/var/lib/odoo/filestore'
```

**Root Cause:**
The host directory mounted as Odoo's filestore was owned by `root`, but Odoo runs as `UID 1000` inside the container.

**Fix:**
```bash
# Run on the host machine
sudo chown -R 1000:1000 ./filestore
docker compose restart odoo
```

---

## 📅 Section 7: Appointment Scheduling & Provider Bugs

---

### ❌ Error 18 — Provider Dropdown Showing Only 2–3 Doctors Instead of 15+

**What Happened:**
In `Bahmni EMR → Manage Appointments → + Add New Appointment`, the **Provider** dropdown showed only 2–3 doctors even though 15+ were active in OpenMRS.

**Root Cause (Backend):**
Providers created manually were missing mandatory provider attributes:
- `Available for appointments = true`
- `practitioner_type = Doctor`

**Root Cause (Frontend — JavaScript Bug):**
The `appointment.js` frontend code had a critical array-indexing bug:
```javascript
// ❌ BROKEN — Only checks attributes[0], ignores all other indexes
e.attributes.length > 0 && e.attributes[0].attributeType.display === gi.v && t.push(v(e))
```
If `Available for appointments` was not stored at index `[0]`, the doctor was silently excluded.

**Fix (Backend — SQL):**
```sql
INSERT INTO provider_attribute (provider_id, attribute_type_id, value_reference, uuid, creator, date_created, voided)
VALUES (14, 4, "ENT", UUID(), 1, NOW(), 0);
```

**Fix (Frontend — Python Patch Script):**
```python
# Extract JS from container
# docker cp bahmni-standard-appointments-1:/usr/local/apache2/htdocs/ /tmp/appointments_html

c = c.replace(
    "e.attributes.length>0&&e.attributes[0].attributeType.display===gi.v&&t.push(v(e))",
    "e&&e.person&&!e.retired&&t.push(v(e))"
)
c = c.replace(
    "return hi.a.find(e.attributes,(function(t){return!t.voided&&!e.retired&&t.value&&t.attributeType.display===gi.v}))",
    "return e&&e.person&&!e.retired"
)

# Inject patched JS back
# docker cp /tmp/appointments_html/. bahmni-standard-appointments-1:/usr/local/apache2/htdocs/
```
Also created `ProviderAutoCreateHelper.java` + on-demand REST sync endpoint:
```
GET /openmrs/ws/rest/v1/appointments/sync-providers
```
**Result:** All 15+ doctors now appear in the provider dropdown ✅

---

### ❌ Error 19 — Duplicate `specialization` Attribute Error

**What Happened:**
```
The attribute 'specialization' may occur at most 1 times.
```
Error appeared when saving a provider in OpenMRS Admin.

**Root Cause:**
The SQL fix for Error 18 accidentally created a duplicate `specialization` attribute for a provider that already had one.

**Fix:**
Manually removed the duplicate specialization entry from the provider's profile in the OpenMRS Admin UI (`/openmrs/admin → Manage Providers`).

---

## 🗂️ Custom Files Added in This Branch

| File / Folder | Purpose |
|---|---|
| `openmrs-module-appointments/` | Custom OpenMRS module with all appointment scheduling fixes |
| `openmrs-module-appointments/Dockerfile` | Optimized Dockerfile with pre-built `.omod` (1-second builds) |
| `openmrs-module-appointments/dist/` | Pre-compiled `appointments-2.2.0-SNAPSHOT.omod` |
| `custom-openerp-atomfeed-service/` | Patched AtomFeed integration service for Odoo sync |
| `bahmni-standard/docker-compose.yml` | Updated with correct service hostnames, env variables, custom image |
| `BAHMNI_APPOINTMENT_SCHEDULING_PROVIDER_FIX.html` | Full Root Cause Analysis & Resolution document |
| `BAHMNI_APPOINTMENT_SCHEDULING_PROVIDER_FIX.md` | Markdown version of the RCA document |

---

## ⚡ 60-Second Deployment SOP (Fresh Server)

```bash
# Step 1: Pull Latest Code
cd ~/sah-work && git pull origin bahmni-fix

# Step 2: Build Custom OpenMRS Image (1 second)
bash rebuild_and_push_openmrs_provider_fix.sh
cd bahmni-standard && docker compose up -d --force-recreate openmrs

# Step 3: Fix Odoo Filestore Permissions
sudo chown -R 1000:1000 ./filestore
docker compose restart odoo

# Step 4: Sync Provider Attributes (wait ~40s for OpenMRS to start)
curl -s "http://localhost/openmrs/ws/rest/v1/appointments/sync-providers"

# Step 5: Apply Frontend JS Patch
docker cp bahmni-standard-appointments-1:/usr/local/apache2/htdocs/ /tmp/appointments_html
python3 patch_appointment_js.py
docker cp /tmp/appointments_html/. bahmni-standard-appointments-1:/usr/local/apache2/htdocs/
```

---

## 👤 Author

**Apar Saran**
Automation & DevOps Intern @ Third AI Platforms Pvt. Ltd.
GitHub: [aparsaran1721](https://github.com/aparsaran1721)
Portfolio Repo: [aparsaran1721/Bahmni-Project](https://github.com/aparsaran1721/Bahmni-Project)
