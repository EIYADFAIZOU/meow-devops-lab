
# MeowMarket DevOps Lab

## Student Information
- Name: Eiyad Faizou
- Student ID: 20222022725
- Department: Software Engineering
- Course: ESOF401 - Software Deployment and Maintenance
- Instructor: Volkan Abur
- Academic Year: 2026-2027

## 1. Project Overview

MeowMarket DevOps Lab is a lightweight Python REST API designed to demonstrate software packaging, automated testing, deployment preparation, monitoring, and centralized logging.

The project implements four phases of the software delivery lifecycle.

## 2. Technologies

| Technology | Purpose |
|---|---|
| Python | Application development |
| Docker | Application packaging |
| Docker Compose | Container orchestration |
| GitHub Actions | Automated build and testing |
| Prometheus | Metrics collection |
| Grafana | Monitoring and visualization |
| Loki | Centralized logging |
| Grafana Alloy | Log collection |

## 3. Architecture

```mermaid
flowchart TD
    GitHub --> CI[GitHub Actions]
    CI --> Build
    Build --> Test
    Test --> Image[Docker Image]
    Image -.-> App[MeowMarket API]

    subgraph Docker Compose
        App
        Prometheus
        Grafana
        Alloy
        Loki
        Prometheus -->|Scrape metrics| App
        App -->|JSON logs| Alloy
        Alloy -->|Send logs| Loki
        Grafana -->|Query metrics| Prometheus
        Grafana -->|Query logs| Loki
    end

    User --> App
```

The CI pipeline builds and tests the image independently. The local environment is deployed using Docker Compose, not a remote production server.

## 4. Installation and Setup

Requirements:
- Docker Desktop
- Docker Compose
- Git

Clone the repository:

```bash
git clone https://github.com/EIYADFAIZOU/meow-devops-lab.git
cd meow-devops-lab
```

Create a file named `.env` containing:

```env
GRAFANA_ADMIN_PASSWORD=YOUR_PASSWORD
```

Replace YOUR_PASSWORD with your own strong password.

Validate and start the system:

```bash
docker compose config --quiet
docker compose up -d --build
docker compose ps
```

## 5. Application Endpoints

| Endpoint | Description |
|---|---|
| / | Application information |
| /products | Product catalog |
| /products/1 | Individual product |
| /health | Application health status |
| /metrics | Prometheus metrics |

## 6. Local Services

| Service | URL |
|---|---|
| MeowMarket API | http://localhost:8000 |
| Grafana | http://localhost:3000 |
| Prometheus | http://localhost:9090 |
| Loki | http://localhost:3100 |
| Alloy | http://localhost:12346 |

Grafana username: admin

Use the password configured in the `.env` file when initializing a fresh Grafana instance.

Check Prometheus targets at:

http://localhost:9090/targets

Check Loki readiness at:

http://localhost:3100/ready

## 7. Automated CI Pipeline

GitHub Actions performs the following operations:

1. Checkout source code.
2. Configure Python.
3. Compile the application.
4. Execute automated tests.
5. Build the Docker image.
6. Perform a container smoke test.
7. Clean up temporary resources.

The workflow runs automatically on pushes and pull requests and can also be triggered manually.

## 8. Monitoring

Prometheus collects application metrics.

Grafana displays four monitoring panels:

- HTTP requests per second.
- Mean application handler duration.
- HTTP 4xx and 5xx responses.
- Prometheus target availability.

The measured handler duration does not include network latency.

## 9. Centralized Logging

Grafana Alloy discovers the application container, collects its structured JSON logs and forwards them to Loki.

Open Grafana Explore and select Loki.

All application logs:

```logql
{app="meowmarket"}
```

Information logs:

```logql
{app="meowmarket"} | json | level="INFO"
```

Warning logs:

```logql
{app="meowmarket"} | json | level="WARNING"
```

Error logs:

```logql
{app="meowmarket"} | json | level="ERROR"
```

## 10. Testing and Demonstration

Generate demonstration traffic using Windows CMD:

```cmd
docker compose exec -T app python - < traffic.py
```

The traffic generator produces successful requests and intentional HTTP errors.

Run the automated tests:

```bash
docker run --rm -v "%cd%\tests:/app/tests:ro" meow-devops-lab-app python -m unittest discover -s tests -v
```

Alternatively, run the tests from the project directory using Python 3.12:

```bash
python -m unittest discover -s tests -v
```

View application logs:

```bash
docker compose logs --tail 20 app
```

## 11. Configuration Files

- Dockerfile: application image configuration.
- docker-compose.yml: service orchestration.
- .github/workflows/ci.yml: automated CI pipeline.
- monitoring/prometheus.yml: metrics collection.
- monitoring/config.alloy: container log collection.
- monitoring/grafana/: dashboard and data source provisioning.
- tests/: automated application tests.
- traffic.py: demonstration traffic generation.

## 12. Security and Limitations

- Published service ports are restricted to localhost.
- The .env file is excluded from Git and Docker builds.
- Grafana anonymous access is disabled.
- Intentional errors are enabled for local testing.
- Docker socket access is used by Alloy and must be treated as privileged access.
- The demonstration environment is not intended for public production use.
- Metrics and logging data are not guaranteed to survive container recreation.

## 13. Troubleshooting

Problems encountered during implementation included:

- Windows component corruption during WSL installation.
- YAML indentation errors.
- Container startup timing during the CI smoke test.
- A Windows port binding conflict affecting Alloy.

These issues were diagnosed and resolved during implementation.

## 14. AI Assistance

ChatGPT assisted with the initial project scaffold, configuration examples, technical explanations, troubleshooting, and documentation. The project was customized, executed, and tested by the student on the local machine and through GitHub Actions.

## 15. Conclusion

MeowMarket DevOps Lab demonstrates application packaging, continuous integration, monitoring, and centralized logging using containerized DevOps tools.

To stop the environment:

```bash
docker compose down
```
