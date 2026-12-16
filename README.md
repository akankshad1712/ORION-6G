
# ◈ ORION 6G
### Open Research & Intelligent Orchestration Network for 6G

<p align="center">
  <strong>A Modular 6G Network Research, Simulation & Intelligence Platform</strong>
  <br/>
  <em>Simulate. Observe. Analyse. Orchestrate. Evolve.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Java-21-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white"/>
  <img src="https://img.shields.io/badge/Spring_Boot-3.4-6DB33F?style=for-the-badge&logo=springboot&logoColor=white"/>
  <img src="https://img.shields.io/badge/Apache_Kafka-Streaming-231F20?style=for-the-badge&logo=apachekafka&logoColor=white"/>
  <img src="https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"/>
  <img src="https://img.shields.io/badge/Next.js-15-000000?style=for-the-badge&logo=nextdotjs&logoColor=white"/>
  <img src="https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
</p>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#technology-stack">Technology</a> •
  <a href="#getting-started">Getting Started</a> •
  <a href="#roadmap">Roadmap</a>
</p>

---

<a id="overview"></a>
## ◈ 01 — THE VISION

**ORION 6G** is a modular research-oriented platform exploring intelligent network simulation, telemetry processing, analytics, and orchestration concepts inspired by emerging sixth-generation communication systems.

It brings together simulation, event-driven processing, backend engineering, data persistence, and monitoring into one extensible software environment.

> Build a research environment where network behaviour can be simulated, observed, measured, analysed, and improved through reproducible experiments.

### Core Capabilities

- Deterministic multi-cell network simulation.
- Network telemetry generation and processing.
- Event-driven communication using Apache Kafka.
- Java-based network control-plane services.
- Structured persistence with PostgreSQL.
- Python-based network analytics.
- Web-based monitoring and visualization.
- Extensible foundations for future network intelligence.

**Project scope:** ORION 6G is a software research prototype. It does not implement a physical 6G radio network or claim 3GPP standards compliance.

---

## ✦ 02 — PLATFORM AT A GLANCE

| Layer | Technology | Responsibility |
|---|---|---|
| Simulation | Python | Generate simulated network telemetry |
| Intelligence | Python | Evaluate network measurements |
| Control Plane | Java, Spring Boot | Expose APIs and process telemetry |
| Event Streaming | Apache Kafka | Transport telemetry events |
| Persistence | PostgreSQL | Store structured network data |
| Dashboard | Next.js, TypeScript | Display metrics and events |
| Infrastructure | Docker Compose | Run local services |
| Contracts | JSON Schema | Define event structure |

### Engineering Principles

| Principle | Description |
|---|---|
| Modularity | Independent components with defined responsibilities |
| Observability | Network measurements should be visible and understandable |
| Reproducibility | Deterministic simulation enables repeatable experiments |
| Extensibility | Architecture supports future algorithms and services |
| Data Consistency | Structured contracts connect producers and consumers |
| Transparency | Implemented capabilities remain distinct from planned work |

---

<a id="architecture"></a>
## ◈ 03 — SYSTEM ARCHITECTURE

```mermaid
flowchart TB
    subgraph SIM["01 · SIMULATION"]
        A["Python Network Simulator"]
        B["Network Metrics Generator"]
        A --> B
    end

    subgraph STREAM["02 · EVENT STREAMING"]
        C["Kafka Producer"]
        D[("Apache Kafka")]
        C --> D
    end

    subgraph CONTROL["03 · CONTROL PLANE"]
        E["Spring Boot REST API"]
        F["Kafka Consumer"]
        G["Telemetry Processing"]
        D --> F
        F --> G
        E --> G
    end

    subgraph DATA["04 · DATA PERSISTENCE"]
        H[("PostgreSQL")]
        G --> H
    end

    subgraph INTELLIGENCE["05 · ANALYTICS"]
        I["Python Intelligence Module"]
    end

    subgraph UI["06 · PRESENTATION"]
        J["Next.js Dashboard"]
        K["Metrics & Recent Events"]
        J --> K
    end

    B --> C
    B --> I
    H --> E
    E --> J
```

### Telemetry Lifecycle

```text
SIMULATION
    |
    v
METRIC GENERATION
    |
    v
KAFKA PRODUCER
    |
    v
APACHE KAFKA
    |
    v
SPRING BOOT CONSUMER
    |
    v
TELEMETRY PROCESSING
    |
    v
POSTGRESQL
    |
    v
REST API
    |
    v
NEXT.JS DASHBOARD
```

---

<a id="technology-stack"></a>
## ⚙ 04 — TECHNOLOGY STACK

### Backend & Simulation

| Technology | Purpose |
|---|---|
| Python 3.11+ | Simulation and analytics |
| Java 21 | Control-plane implementation |
| Spring Boot 3.4 | REST API and application framework |
| Maven | Java dependency management |
| Pytest | Python automated testing |

### Data Engineering

| Technology | Purpose |
|---|---|
| Apache Kafka | Event streaming |
| PostgreSQL | Relational database |
| JSON Schema | Telemetry contracts |

### Frontend & Infrastructure

| Technology | Purpose |
|---|---|
| Next.js 15 | Web application |
| React | User interface |
| TypeScript | Type-safe frontend |
| CSS | Dashboard styling |
| Docker | Containerization |
| Docker Compose | Local multi-service environment |

---

## ◈ 05 — REPOSITORY STRUCTURE

```text
ORION-6G/
│
├── apps/
│   ├── simulator/
│   │   ├── src/orion_simulator/
│   │   │   ├── cli.py
│   │   │   ├── engine.py
│   │   │   ├── models.py
│   │   │   └── __init__.py
│   │   ├── tests/
│   │   ├── Dockerfile
│   │   └── pyproject.toml
│   │
│   ├── intelligence/
│   │   ├── src/orion_intelligence/
│   │   │   └── evaluate.py
│   │   ├── tests/
│   │   └── pyproject.toml
│   │
│   ├── control-plane/
│   │   ├── src/main/java/io/orion/control/
│   │   │   ├── OrionApplication.java
│   │   │   ├── TelemetryController.java
│   │   │   ├── TelemetryEvent.java
│   │   │   ├── TelemetryKafkaConsumer.java
│   │   │   └── TelemetryRepository.java
│   │   ├── src/main/resources/
│   │   ├── src/test/
│   │   ├── Dockerfile
│   │   └── pom.xml
│   │
│   └── web/
│       ├── app/
│       │   ├── globals.css
│       │   ├── layout.tsx
│       │   └── page.tsx
│       ├── Dockerfile
│       ├── package.json
│       └── tsconfig.json
│
├── contracts/
│   └── telemetry-event-v1.schema.json
│
├── database/
│   └── init/
│       └── 001_schema.sql
│
├── infra/
│   └── docker-compose.yml
│
├── docs/
│   ├── architecture.md
│   ├── operations.md
│   ├── research-methodology.md
│   └── security.md
│
├── scripts/
│   ├── run-analysis.ps1
│   └── run-simulator.ps1
│
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

---

<a id="getting-started"></a>
## 🚀 06 — GETTING STARTED

### Prerequisites

| Requirement | Version |
|---|---|
| Python | 3.11+ |
| Java | 21 |
| Node.js | 20+ |
| Docker Desktop | Recent version |
| Git | Recent version |

### Step 1 — Clone Repository

```powershell
git clone https://github.com/akankshad1712/ORION-6G.git

cd ORION-6G
```

### Step 2 — Configure Environment

```powershell
Copy-Item .env.example .env
```

Review the environment configuration before starting services.

Never commit actual secrets or production credentials.

### Step 3 — Launch the Platform

```powershell
docker compose -f infra/docker-compose.yml up --build
```

Docker Compose builds and starts the services defined in the project configuration.

### Step 4 — Access the Applications

| Service | URL |
|---|---|
| Web Dashboard | http://localhost:3000 |
| API Health | http://localhost:8080/actuator/health |
| Telemetry Metrics | http://localhost:8080/api/v1/metrics |

### Step 5 — Stop Services

```powershell
docker compose -f infra/docker-compose.yml down
```

To remove persisted volumes too:

```powershell
docker compose -f infra/docker-compose.yml down -v
```

**Warning:** Removing volumes deletes local persisted database and broker data.

---

## 🧪 07 — INDIVIDUAL MODULE EXECUTION

### Python Simulator

```powershell
cd apps/simulator

python -m pip install -e .

orion-sim
```

### Python Analytics

```powershell
cd apps/intelligence

python -m pip install -e .

python -m orion_intelligence.evaluate
```

### Python Tests

Run from the repository root:

```powershell
python -m pip install pytest

python -m pytest apps/simulator/tests -v

python -m pytest apps/intelligence/tests -v
```

### Java Tests

```powershell
cd apps/control-plane

mvn test
```

---

## 🔌 08 — CONTROL PLANE API

The Java control plane provides REST endpoints for health monitoring and telemetry operations.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/actuator/health` | Application health |
| POST | `/api/v1/telemetry` | Submit telemetry |
| GET | `/api/v1/metrics` | Retrieve metrics |
| GET | `/api/v1/telemetry/recent` | Retrieve recent telemetry |
| POST | `/api/v1/experiments` | Create experiment |

Base URL:

```text
http://localhost:8080
```

### Health Check

```powershell
Invoke-RestMethod http://localhost:8080/actuator/health
```

### Metrics Request

```powershell
Invoke-RestMethod http://localhost:8080/api/v1/metrics
```

**Implementation note:** Verify individual routes against the current controller code. The table describes the intended API surface and should not be treated as proof that every operation has been integration-tested.

---

## 📡 09 — TELEMETRY CONTRACT

ORION 6G uses structured telemetry events to represent simulated network observations.

| Field | Description |
|---|---|
| `eventId` | Unique event identifier |
| `cellId` | Simulated network cell |
| `timestamp` | Event timestamp |
| `activeUes` | Active user-equipment count |
| `latencyMs` | Observed latency |
| `throughputMbps` | Simulated throughput |
| `packetLossRate` | Simulated packet-loss measurement |

Schema location:

```text
contracts/telemetry-event-v1.schema.json
```

The contract provides a common structure for telemetry producers and consumers.

---

## 🧠 10 — RESEARCH DIRECTIONS

The modular design provides a foundation for future exploration.

| Research Area | Potential Extension |
|---|---|
| Network Intelligence | ML-based congestion prediction |
| Resource Allocation | Dynamic resource scheduling |
| Network Slicing | Slice-aware resource management |
| Edge Computing | Edge workload placement |
| Reliability | Failure detection and recovery |
| Security | Telemetry authentication |
| Observability | Distributed tracing |
| Experimentation | Reproducible benchmarks |

These are potential extensions, not claims of completed functionality.

---

<a id="roadmap"></a>
## 🗺 11 — DEVELOPMENT ROADMAP

```mermaid
flowchart LR
    A["01<br/>Simulation"]
    B["02<br/>Telemetry"]
    C["03<br/>Control Plane"]
    D["04<br/>Dashboard"]
    E["05<br/>Intelligence"]
    F["06<br/>Advanced Research"]

    A --> B --> C --> D --> E --> F
```

| Phase | Objective | Status |
|---|---|---|
| 01 | Python simulation foundation | Implemented baseline |
| 02 | Telemetry pipeline | Initial implementation |
| 03 | Java control plane | Initial implementation |
| 04 | Web dashboard | Initial implementation |
| 05 | Advanced ML intelligence | Planned |
| 06 | Advanced network research | Planned |

---

## 🔐 12 — SECURITY & RELIABILITY

Security and reliability are important considerations for network-management systems.

### Current Engineering Considerations

- Environment-based configuration.
- Structured telemetry contracts.
- Database persistence.
- Service separation.
- Input validation.
- Automated tests.

### Production Hardening Opportunities

- Authentication and authorization.
- Secure Kafka configuration.
- Database access controls.
- TLS communication.
- Idempotent event processing.
- Retry and dead-letter handling.
- High availability.
- Disaster recovery.
- Load and resilience testing.
- Production monitoring.

See:

- [Security Documentation](docs/security.md)
- [Operations Documentation](docs/operations.md)

---

## 📊 13 — TESTING STRATEGY

| Layer | Testing Focus |
|---|---|
| Simulator | Deterministic simulation behaviour |
| Analytics | Metric calculations |
| Control Plane | Application and API behaviour |
| Database | Persistence and schema compatibility |
| Messaging | Kafka integration |
| Frontend | Dashboard rendering |
| System | End-to-end communication |

The repository includes test files, but successful execution and end-to-end integration should be verified separately before claiming full system validation.

---

## 📚 14 — DOCUMENTATION

| Document | Description |
|---|---|
| [Architecture](docs/architecture.md) | System architecture |
| [Operations](docs/operations.md) | Setup and troubleshooting |
| [Research Methodology](docs/research-methodology.md) | Experiment methodology |
| [Security](docs/security.md) | Security considerations |

---

## ⚖ 15 — SCOPE & LIMITATIONS

ORION 6G is an experimental software research platform.

It does not currently claim to provide:

- A physical 6G radio access network.
- Real over-the-air transmission.
- 3GPP standards compliance.
- Commercial telecom-grade network slicing.
- Production-scale distributed infrastructure.
- Validated real-world network performance.
- A trained production-ready autonomous network intelligence system.

All simulation results represent software-generated observations.

---

## 🌌 16 — LONG-TERM VISION

The long-term vision is to evolve ORION 6G into an extensible research environment for intelligent network operations.

Potential directions include:

- Multi-cell simulation experiments.
- AI-assisted network optimization.
- Predictive congestion management.
- Network slicing experiments.
- Edge intelligence integration.
- Automated fault analysis.
- Reproducible research benchmarks.
- Advanced telemetry visualization.

> The goal: make network behaviour measurable, experimentation reproducible, and intelligent network research more accessible.

---

## 👩‍💻 AUTHOR

**Akanksha Deshmukh**

Software Engineer | Backend Development | Python | Java | AI/ML

- GitHub: [@akankshad1712](https://github.com/akankshad1712)
- LinkedIn: [Akanksha Deshmukh](https://www.linkedin.com/in/akanksha-deshmukh-26210b244)

---

## 📄 LICENSE

Distributed under the MIT License.

See [LICENSE](LICENSE) for details.

---

<p align="center">
  <strong>◈ ORION 6G</strong>
  <br/>
  <em>Engineering the foundations of intelligent network research.</em>
  <br/><br/>
  SIMULATE · OBSERVE · ANALYSE · ORCHESTRATE · EVOLVE
</p>
