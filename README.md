# MeowMarket DevOps Lab — learning starter

This is an independent, small Python catalog API, not the existing Laravel store. It is a reference to study, adapt and test yourself for ESOF401. The assignment asks students to write and explain their own tool configurations and to briefly disclose AI assistance. Do not submit unchanged configurations or claim evidence you did not collect.

## 1. Prerequisites
- Docker Desktop running in Linux container mode (Compose v2).
- Git, a GitHub account, and Python 3.12 (for local tests and traffic generation).
- Run all commands in this project's root. Stop other local services using ports 8000, 9090 or 3000.

## 2. Understand and personalize
- `app.py`: three catalog-related routes (`/`, `/products`, `/products/1`), health and metrics, plus an optional intentional-error route for local demonstrations. Structured JSON logs go to stdout/stderr. Metrics are held in memory and reset when the app restarts.
- `Dockerfile`: base runtime, working directory, copied source, non-root user, and startup command.
- `docker-compose.yml`: app, Prometheus, Grafana, local-only published ports, health check and mounts. Before running Docker Compose, create a `.env` file containing `GRAFANA_ADMIN_PASSWORD=YOUR_PASSWORD` and replace YOUR_PASSWORD with your own strong password. Never commit the `.env` file or expose this demo to the internet.
- `.github/workflows/ci.yml`: compiles, tests, packages and smoke-tests on every push/PR. This demonstrates the CI/CD phase required by the brief, not automatic deployment to a remote production host.
- `monitoring/prometheus.yml`: pulls `/metrics` every five seconds over the Compose network using `app:8000`.
- Grafana provisioning: automatically installs Prometheus and a four-panel dashboard. Edit the dashboard JSON title to include your name or student ID before capturing evidence. Change and explain your own configuration choices. Mean handler duration measures application handling before sending the response, not network latency.

## 3. Verify locally
```bash
python -m unittest discover -s tests -v
docker compose config
docker compose up -d --build
docker compose ps
```
On Windows, `py -3` can replace `python` if needed. Open these local URLs in your browser:
- http://localhost:8000/health — JSON health status
- http://localhost:8000/products — demo products
- http://localhost:8000/metrics — Prometheus text exposition
- http://localhost:9090/targets — check that `meowmarket` is UP
- http://localhost:3000 — Grafana, user `admin`, password you supplied or local lab fallback. Open Dashboards > MeowMarket DevOps Lab.

Generate traffic for about a minute after Prometheus starts scraping:
```bash
python traffic.py
docker compose logs app
```
Expected responses include 200, 404 and 500. The last two are deliberate for the local lab. Check the dashboard's last 15 minutes and enable refresh. Save actual screenshots of the API, Compose status, targets, dashboard and structured logs. Add your own name or student ID visibly to the application or dashboard. No screenshots are included because the containers have not been run in the assistant environment.

## 4. Public GitHub repository
Create an empty public repository on your own GitHub account. Inspect all files for secrets before pushing. The following commands assume Git is installed and configured:
```bash
git init
git add .
git commit -m "Initialize DevOps lab"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Open the Actions tab and verify the actual run. Capture a screenshot showing Build, Test, Package and Smoke test. A green result is not guaranteed until the workflow actually runs. Correct any failures and rerun it. Pushing a container image to a registry is an optional extension, not implemented here.

## 5. Architecture (starter diagram to redraw and explain)
```mermaid
flowchart TD
  Git[Public GitHub repository] --> CI[GitHub Actions: compile / test / build image / smoke test]
  CI --> Image[Docker image]
  subgraph Local[Local Docker Compose environment]
    App[Python catalog API]
    Prom[Prometheus]
    Graf[Grafana]
    Prom -->|scrape HTTP /metrics| App
    Graf -->|PromQL queries| Prom
    App --> Logs[JSON logs in Docker]
  end
  Image -.->|same Dockerfile used locally; no remote deployment| App
  User[Browser / traffic.py] --> App
```

## 6. Report and grading checklist
See `REPORT-PLAN.md`. It is a worksheet, not an evidence-based finished report. The required three phases are packaging, deployment/CI, monitoring. Grafana and Prometheus count together. Application logging alone is not the optional fourth-phase logging tool, and no bonus tool is configured here.

To stop containers: `docker compose down`. This removes the containers, and this minimal lab does not explicitly persist metrics/dashboard state between recreations. The application holds no real customer data.

## Verification performed before packaging
The five Python unit/integration tests passed locally in the assistant's environment. Docker Compose, image pulls, GitHub Actions and live dashboards were not executed in that environment and must be verified by the student.
