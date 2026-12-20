# Uptime Checker

Monitors a list of URLs periodically, logs results to CSV, and exposes a live Flask Status API deployed on AWS EC2.

## Live Demo (No Setup Needed)
Deployed on AWS EC2 (Ubuntu) with a permanent Elastic IP, served by `gunicorn` on port `8000` and managed by `systemd` (`uptime-api.service`):
- `http://77.114.58.141:8000/ping` — returns `{"status":"ok"}`, confirming the API is up.
- `http://77.114.58.141:8000/status` — reads `urls.txt` and checks each URL live.

## Features
- **Periodic Checker (`uptime_checker.py`):** Checks each URL in `urls.txt` every 10 seconds with a 3-second timeout and logs `UP`, `DOWN`, or `TIMEOUT` to `log.csv`. A URL is `UP` on any `2xx` HTTP response.
- **Status API (`status_api.py`):** Flask API with `/ping` and live `/status` endpoints.
- **Shell Health Check (`healthcheck.sh`):** Bash script using `curl` that prints `OK`/`DOWN` and exits `0` on HTTP `200` or `1` otherwise.
- **Automated Tests & CI (`test_api.py`, `.github/workflows/test.yml`):** `pytest` check on `/ping` using Flask's test client, run automatically via GitHub Actions on every push.

## Run Locally (Optional)
Requires Python 3.

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Add one full URL per line in `urls.txt` (e.g., `https://www.google.com`).
3. Run the periodic checker (`Ctrl+C` to stop):
   ```bash
   python3 uptime_checker.py
   ```
4. Run the Status API locally:
   ```bash
   python3 status_api.py
   ```
   Open `http://127.0.0.1:5002/ping` or `http://127.0.0.1:5002/status`.
5. Run the health check script or test suite:
   ```bash
   ./healthcheck.sh
   pytest
   ```
