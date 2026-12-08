# Automated REST API Security Testing Pipeline (OWASP ZAP & GitHub Actions)

A practical "shift-left" DevSecOps proof-of-concept demonstrating how **OWASP ZAP** can be integrated into **GitHub Actions** to automatically scan REST APIs using OpenAPI specifications on every code commit.

## 🔍 How It Works
1. **API Service (`app.py`):** A lightweight Python **FastAPI** service exposing an auto-generated OpenAPI schema (`/openapi.json`).
2. **Automated DAST (`zap-api-scan.yml`):** On every push, GitHub Actions spins up the API and triggers `zaproxy/action-api-scan` to parse `openapi.json` and run active/passive API vulnerability scans.
3. **Security Reporting:** Generates and archives an HTML vulnerability report (`zap-api-report`) as a downloadable build artifact.

## 🛡️ Before vs. After Remediation

| File | Security Posture | Key Findings |
| :--- | :--- | :--- |
| **`Before(Vulnerable)app.py`** | Intentionally Vulnerable | Flagged for **SQL Injection** (raw f-string query), unhandled stack traces, and **missing HTTP security headers**. |
| **`app.py`** | Hardened / Remediated | **High: 0, Medium: 0.** Patched using parameterized SQL queries, structured error handling, and custom security header middleware (`X-Content-Type-Options`, `X-Frame-Options`, `Cache-Control`). |

## 🛠️ Tech Stack
* **Security Testing:** OWASP ZAP (`action-api-scan`), OpenAPI 3.0
* **CI/CD:** GitHub Actions
* **Backend:** Python, FastAPI, Uvicorn, SQLite
