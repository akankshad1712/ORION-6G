# ◈ ORION 6G
### AI-Native RAN Intelligence · Digital Twin · Safe Network Orchestration

A CPU-first, locally runnable research platform for experimenting with telemetry-driven decision support in a simulated multi-cell Radio Access Network (RAN).

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-21-ED8B00?logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.4-6DB33F?logo=springboot&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)
![Kafka](https://img.shields.io/badge/Kafka-Event%20Streaming-231F20?logo=apachekafka&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-15-000000?logo=nextdotjs&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue)

> **Scope:** ORION 6G is a software research testbed. It does not transmit radio signals, control live telecom infrastructure, claim 3GPP/O-RAN certification, or demonstrate real-world 6G performance.

---

## 1. What it does

ORION provides an end-to-end local workflow:

1. A deterministic Python simulator generates per-cell RAN-like telemetry.
2. The simulator publishes telemetry events to Kafka (or writes JSONL in standalone mode).
3. A Java Spring Boot control plane accepts telemetry, persists records in PostgreSQL, and exposes experiment/metrics APIs.
4. A lightweight Python intelligence module computes baselines and flags congestion candidates.
5. A Next.js dashboard displays current cell metrics from the control-plane API.
6. Tests validate the simulator, analytics, and Java API boundaries.

The current implementation uses transparent rule-based congestion detection. It is intentionally not marketed as a trained production ML model.

## 2. Architecture

```mermaid
flowchart LR
    SIM[Python RAN-like Simulator] -->|Telemetry JSON| K[(Kafka)]
    SIM -->|Standalone JSONL| JSONL[(JSONL file)]
    K --> CP[Java Spring Boot Control Plane]
    CP --> DB[(PostgreSQL)]
    CP --> API[REST API]
    API --> UI[Next.js Dashboard]
    JSONL --> INT[Python Intelligence Baseline]
    DB --> AUD[Persisted telemetry and audit-ready records]
```

### Service responsibilities

| Component | Responsibility | Implementation |
|---|---|---|
| Simulator | Deterministic multi-cell telemetry | Python |
| Intelligence | Aggregation and congestion baseline | Python |
| Event transport | Telemetry topic | Kafka |
| Control plane | Ingestion and read APIs | Java 21 / Spring Boot |
| Persistence | Telemetry records | PostgreSQL |
| Web console | Live metrics view | Next.js / TypeScript |
| Local environment | Service orchestration | Docker Compose |

## 3. Repository structure

```text
ORION-6G-Full/
├── apps/
│   ├── simulator/                 # Python deterministic simulator
│   ├── intelligence/              # JSONL metrics and congestion baseline
│   ├── control-plane/              # Spring Boot REST + Kafka consumer
│   └── web/                        # Next.js dashboard
├── database/
│   └── init/001_schema.sql
├── contracts/
│   └── telemetry-event-v1.schema.json
├── infra/
│   └── docker-compose.yml
├── scripts/
│   ├── run-simulator.ps1
│   └── run-analysis.ps1
├── docs/
│   ├── architecture.md
│   ├── research-methodology.md
│   ├── security.md
│   └── operations.md
├── .env.example
├── .gitignore
└── README.md
```

## 4. Quick start (Docker)

### Requirements

- Docker Desktop with Compose v2
- 8 GB RAM recommended for the lightweight local profile
- Ports `3000`, `8080`, `5432`, `9092` available

### Start the platform

```powershell
Copy-Item .env.example .env
docker compose -f infra/docker-compose.yml up --build
```

Open:
- Dashboard: http://localhost:3000
- Control-plane health: http://localhost:8080/actuator/health
- API metrics: http://localhost:8080/api/v1/metrics
- Kafka broker: `localhost:9092` (host access)

The simulator runs as a one-shot container and publishes a small deterministic telemetry batch to Kafka. The control-plane consumer stores events in PostgreSQL.

### Generate another telemetry batch

In a second terminal:

```powershell
docker compose -f infra/docker-compose.yml run --rm simulator
```

### Stop

```powershell
docker compose -f infra/docker-compose.yml down
```

To remove local database and Kafka data too:

```powershell
docker compose -f infra/docker-compose.yml down -v
```

## 5. Run Python modules without Docker

Python 3.11+ is required.

```powershell
cd apps/simulator
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m orion_simulator.cli --cells 3 --steps 60 --out ../../telemetry.jsonl
```

Analyse generated telemetry:

```powershell
cd ../intelligence
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m orion_intelligence.evaluate --input ../../telemetry.jsonl
```

Run tests from each Python module:

```powershell
python -m pip install pytest
pytest
```

## 6. API

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/actuator/health` | Service health |
| `GET` | `/api/v1/metrics` | Latest aggregate metrics |
| `GET` | `/api/v1/telemetry?limit=100` | Recent telemetry |
| `POST` | `/api/v1/telemetry` | Ingest one telemetry event |
| `GET` | `/api/v1/experiments` | List experiment records |

Example event:

```json
{
  "eventId": "demo-cell-1-0001",
  "scenarioId": "baseline",
  "cellId": "cell-1",
  "timestamp": "2026-01-01T00:00:00Z",
  "throughputMbps": 82.5,
  "latencyMs": 18.2,
  "packetLossPct": 0.4,
  "utilizationPct": 71.0,
  "activeUes": 24
}
```

## 7. Research plan

| Experiment | Question | Baseline | Metrics |
|---|---|---|---|
| R1: Congestion signal | Can telemetry identify high-load cells? | Fixed utilization threshold | Precision, recall, false alarms |
| R2: Traffic variation | How do metrics change with offered load? | Seeded simulator scenarios | Throughput, latency, loss |
| R3: Event reliability | Are duplicate events safely handled? | Repeated event IDs | Duplicate count, stored records |

Do not report performance gains until you run controlled experiments with repeated seeds and publish the results.

## 8. Safety and engineering boundaries

- AI/rule output is advisory; it cannot directly configure radio equipment.
- Telemetry values are simulated and are not measurements from a live network.
- Event IDs are unique and database ingestion is idempotent.
- Secrets belong in environment variables, never in source control.
- The included local credentials are development-only defaults.
- Kafka and PostgreSQL are single-node development services, not production HA deployments.
- Add authentication, authorization, TLS, retention policies, load testing, and operational alerting before any real deployment.

## 9. Roadmap

- [x] Deterministic multi-cell telemetry simulator
- [x] JSONL export and baseline analytics
- [x] Kafka telemetry publishing
- [x] Java REST ingestion and Kafka consumer
- [x] PostgreSQL persistence with event idempotency
- [x] Next.js metrics dashboard
- [ ] Trained forecasting/anomaly models with held-out evaluation
- [ ] Policy-gated optimization and rollback workflow
- [ ] O-RAN/Sionna research adapters
- [ ] Authentication, TLS, production hardening and multi-node resilience

## 10. Local development commands

```powershell
# Validate compose configuration
docker compose -f infra/docker-compose.yml config

# Build and start
docker compose -f infra/docker-compose.yml up --build

# Inspect logs
docker compose -f infra/docker-compose.yml logs -f control-plane

# Check repository changes
git status
```

## 11. Honest project status

This repository is a functional local prototype spanning the simulator, event pipeline, API, persistence, baseline analytics and dashboard. It is not a production telecom platform or proof of Principal Engineer-level operating experience. Its value comes from implementing, testing, measuring and explaining the trade-offs as the system evolves.

**ORION 6G · Research with evidence. Architecture with accountability.**
