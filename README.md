# ◈ ORION 6G

### Open Research & Intelligent Orchestration Network for 6G

\<p align="center">
&#x20; \<strong>A Modular 6G Network Research, Simulation & Intelligence Platform\</strong>
\</p>

\<p align="center">
&#x20; \<em>Simulate. Observe. Analyse. Orchestrate. Evolve.\</em>
\</p>

\<p align="center">
&#x20; ![Python]\([https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge\&logo=python\&logoColor=white))
&#x20; ![Java]\([https://img.shields.io/badge/Java-21-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white](https://img.shields.io/badge/Java-21-ED8B00?style=for-the-badge\&logo=openjdk\&logoColor=white))
&#x20; ![Spring Boot]\([https://img.shields.io/badge/Spring%20Boot-3.4-6DB33F?style=for-the-badge&logo=springboot&logoColor=white](https://img.shields.io/badge/Spring%20Boot-3.4-6DB33F?style=for-the-badge\&logo=springboot\&logoColor=white))
&#x20; ![Kafka]\([https://img.shields.io/badge/Apache%20Kafka-Streaming-231F20?style=for-the-badge&logo=apachekafka&logoColor=white](https://img.shields.io/badge/Apache%20Kafka-Streaming-231F20?style=for-the-badge\&logo=apachekafka\&logoColor=white))
&#x20; ![PostgreSQL]\([https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge&logo=postgresql&logoColor=white](https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge\&logo=postgresql\&logoColor=white))
&#x20; ![Next.js]\([https://img.shields.io/badge/Next.js-15-000000?style=for-the-badge&logo=nextdotjs&logoColor=white](https://img.shields.io/badge/Next.js-15-000000?style=for-the-badge\&logo=nextdotjs\&logoColor=white))
&#x20; ![Docker]\([https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge\&logo=docker\&logoColor=white))
\</p>

\<p align="center">
&#x20; \<a href="#-overview">Overview\</a> •
&#x20; \<a href="#-architecture">Architecture\</a> •
&#x20; \<a href="#-technology-stack">Technology\</a> •
&#x20; \<a href="#-quick-start">Quick Start\</a> •
&#x20; \<a href="#-api-reference">API\</a> •
&#x20; \<a href="#-roadmap">Roadmap\</a>
\</p>

---

## ◈ 01 — Project Overview

**ORION 6G** is a modular research-oriented platform designed to explore network simulation, telemetry processing, intelligent analytics, and network orchestration concepts inspired by emerging sixth-generation (6G) communication systems.

The platform combines a deterministic Python-based network simulator, an analytics module, a Java Spring Boot control plane, Kafka-based telemetry ingestion, PostgreSQL persistence, and a Next.js monitoring interface.

Rather than attempting to implement a complete 6G telecommunications network, ORION 6G provides an extensible software environment for experimenting with selected network-management concepts.

### The Core Idea

Modern communication networks need more than connectivity. They need systems that can:

- Observe network conditions.
- Process high-volume telemetry.
- Identify performance degradation.
- Evaluate network behaviour.
- Support automated operational decisions.
- Provide visibility into network performance.

ORION 6G explores these capabilities through a modular and extensible architecture.

> **Research positioning:** ORION 6G is a software research prototype inspired by 6G network architecture concepts. It is not a standards-compliant 6G implementation, a live radio access network, or a replacement for telecommunications infrastructure.

---

## ✦ 02 — Platform Capabilities

| Capability              | Implementation       | Purpose                                  |
| ----------------------- | -------------------- | ---------------------------------------- |
| Network simulation      | Python               | Generate deterministic network telemetry |
| Analytics engine        | Python               | Evaluate network measurements            |
| Control plane           | Java + Spring Boot   | Expose APIs and manage telemetry         |
| Event streaming         | Apache Kafka         | Transport telemetry events               |
| Data persistence        | PostgreSQL           | Store telemetry and experiment data      |
| Monitoring interface    | Next.js + TypeScript | Display metrics and recent events        |
| Container orchestration | Docker Compose       | Run local development services           |
| Event contracts         | JSON Schema          | Define telemetry structure               |

### Design Principles

1. **Modularity:** Independent components with clearly defined responsibilities.
2. **Observability:** Make network behaviour measurable and understandable.
3. **Reproducibility:** Use deterministic simulation inputs for repeatable experiments.
4. **Extensibility:** Keep interfaces open for future algorithms and services.
5. **Data consistency:** Define structured telemetry contracts.
6. **Engineering transparency:** Clearly distinguish implemented features from future research work.

---

## ◈ 03 — System Architecture

```mermaid
flowchart TB
    subgraph SIM["01 · SIMULATION LAYER"]
        A["Python Network Simulator"]
        B["Network Metrics Generator"]
        A --> B
    end

    subgraph STREAM["02 · EVENT STREAMING"]
        C["Kafka Producer"]
        D["Apache Kafka"]
        C --> D
    end

    subgraph CONTROL["03 · CONTROL PLANE"]
        E["Spring Boot API"]
        F["Kafka Consumer"]
        G["Telemetry Processing"]
        D --> F
        F --> G
        E --> G
    end

    subgraph DATA["04 · DATA LAYER"]
        H[("PostgreSQL")]
        G --> H
    end

    subgraph INTEL["05 · INTELLIGENCE"]
        I["Python Analytics"]
    end

    subgraph PRESENTATION["06 · PRESENTATION"]
        J["Next.js Dashboard"]
        K["Metrics & Recent Events"]
        J --> K
    end

    B --> C
    H --> E
    E --> J
    B --> I

    classDef simulation fill:#172554,stroke:#60A5FA,color:#FFFFFF
    classDef streaming fill:#3F1D0B,stroke:#FB923C,color:#FFFFFF
    classDef control fill:#102D24,stroke:#34D399,color:#FFFFFF
    classDef data fill:#312E81,stroke:#A5B4FC,color:#FFFFFF
    classDef intelligence fill:#3B0764,stroke:#C084FC,color:#FFFFFF
    classDef presentation fill:#164E63,stroke:#22D3EE,color:#FFFFFF

    class A,B simulation
    class C,D streaming
    class E,F,G control
    class H data
    class I intelligence
    class J,K presentation
```

### Data Flow

| Stage | Component     | Responsibility                        |
| ----- | ------------- | ------------------------------------- |
| 01    | Simulator     | Generates simulated network events    |
| 02    | Producer      | Publishes telemetry messages          |
| 03    | Kafka         | Transports events                     |
| 04    | Consumer      | Receives telemetry messages           |
| 05    | Control plane | Processes and exposes telemetry       |
| 06    | PostgreSQL    | Persists structured data              |
| 07    | Analytics     | Evaluates simulation measurements     |
| 08    | Dashboard     | Displays metrics and recent telemetry |

---

## ⚙ 04 — Technology Stack

### Backend Engineering

| Technology      | Role                                 |
| --------------- | ------------------------------------ |
| Java 21         | Control-plane implementation         |
| Spring Boot 3.4 | REST APIs and application framework  |
| Maven           | Java dependency and build management |
| Python          | Simulation and analytics             |
| Pytest          | Python automated tests               |

### Data & Messaging

| Technology   | Role                          |
| ------------ | ----------------------------- |
| Apache Kafka | Event streaming               |
| PostgreSQL   | Relational persistence        |
| JSON Schema  | Telemetry contract validation |

### Frontend & Infrastructure

| Technology     | Role                            |
| -------------- | ------------------------------- |
| Next.js 15     | Web application framework       |
| React          | User interface                  |
| TypeScript     | Frontend type safety            |
| CSS            | Dashboard styling               |
| Docker         | Containerization                |
| Docker Compose | Local multi-service environment |

---

## ◈ 05 — Repository Structure

```text
ORION-6G/
│
├── apps/
│   │
│   ├── simulator/
│   │   ├── src/orion_simulator/
│   │   │   ├── __init__.py
│   │   │   ├── cli.py
│   │   │   ├── engine.py
│   │   │   └── models.py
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

*Note: The repository may also contain earlier research documents, experiments, tests, and supporting configuration files.*

---

## 🚀 06 — Quick Start

### Prerequisites

Install the following tools before running the complete local environment:

| Tool           | Purpose                   |
| -------------- | ------------------------- |
| Git            | Source control            |
| Docker Desktop | Containers                |
| Docker Compose | Multi-service startup     |
| Python 3.11+   | Simulator and analytics   |
| Java 21        | Spring Boot control plane |
| Node.js 20+    | Next.js application       |

**Recommended local environment:** Windows 11 with PowerShell and Docker Desktop.

### Step 1 — Clone the Repository

```bash
git clone https://github.com/akankshad1712/ORION-6G.git

cd ORION-6G
```

### Step 2 — Configure Environment

PowerShell:

```powershell
Copy-Item .env.example .env
```

Review `.env` and update configuration values if required.

Do not commit real credentials or production secrets.

### Step 3 — Start the Platform

From the repository root:

```powershell
docker compose -f infra/docker-compose.yml up --build
```

This command builds and starts the services defined in the Compose configuration.

The first build may take several minutes because container images and application dependencies may need to be downloaded.

### Step 4 — Access the Services

| Service            | Local URL                                                                      |
| ------------------ | ------------------------------------------------------------------------------ |
| Web dashboard      | [http://localhost:3000](http://localhost:3000)                                 |
| Spring Boot health | [http://localhost:8080/actuator/health](http://localhost:8080/actuator/health) |
| Telemetry metrics  | [http://localhost:8080/api/v1/metrics](http://localhost:8080/api/v1/metrics)   |

The Kafka broker and PostgreSQL database are infrastructure services and do not necessarily expose browser-based interfaces.

### Step 5 — Stop the Platform

```powershell
docker compose -f infra/docker-compose.yml down
```

To remove the Compose-managed volumes as well:

```powershell
docker compose -f infra/docker-compose.yml down -v
```

**Warning:** The `-v` option deletes persisted local database and broker data.

---

## 🧪 07 — Running Individual Modules

The modules can also be explored independently.

### Python Network Simulator

Move into the simulator directory:

```powershell
cd apps/simulator
```

Install the project:

```powershell
python -m pip install -e .
```

Run the command-line simulator:

```powershell
orion-sim
```

Return to the root directory:

```powershell
cd ../..
```

### Python Intelligence Module

```powershell
cd apps/intelligence

python -m pip install -e .

python -m orion_intelligence.evaluate

cd ../..
```

The analytics module provides a baseline evaluation workflow. It should not be interpreted as a trained or production-ready AI model.

### Run Python Tests

From the repository root:

```powershell
python -m pip install pytest
```

Simulator tests:

```powershell
python -m pytest apps/simulator/tests -v
```

Analytics tests:

```powershell
python -m pytest apps/intelligence/tests -v
```

---

## 🔌 08 — API Reference

The Spring Boot control plane exposes REST endpoints for health monitoring, telemetry, and experiment-related operations.

| Method | Endpoint                   | Purpose                   |
| ------ | -------------------------- | ------------------------- |
| GET    | `/actuator/health`         | Application health        |
| POST   | `/api/v1/telemetry`        | Submit telemetry          |
| GET    | `/api/v1/metrics`          | Retrieve metrics          |
| GET    | `/api/v1/telemetry/recent` | Retrieve recent telemetry |
| POST   | `/api/v1/experiments`      | Create an experiment      |

Base URL:

```text
http://localhost:8080
```

### Example Health Check

```powershell
Invoke-RestMethod http://localhost:8080/actuator/health
```

### Example Metrics Request

```powershell
Invoke-RestMethod http://localhost:8080/api/v1/metrics
```

### API Documentation Status

These routes describe the intended control-plane interface. Verify each route against the current controller implementation before relying on it; not every operation is necessarily implemented or integration-tested in the current repository version.

---

## 📡 09 — Telemetry Model

ORION 6G uses structured telemetry events to represent simulated network observations.

A typical event may include:

| Field            | Description                       |
| ---------------- | --------------------------------- |
| `eventId`        | Unique event identifier           |
| `cellId`         | Simulated network cell            |
| `timestamp`      | Event timestamp                   |
| `activeUes`      | Active user-equipment count       |
| `latencyMs`      | Observed latency                  |
| `throughputMbps` | Simulated throughput              |
| `packetLossRate` | Simulated packet-loss measurement |

The event contract is maintained at:

```text
contracts/telemetry-event-v1.schema.json
```

The schema is intended to provide a consistent structure between event producers and consumers.

---

## 🧠 10 — Research & Engineering Directions

ORION 6G is structured to support future exploration in the following areas.

| Research Area        | Possible Extension                         |
| -------------------- | ------------------------------------------ |
| Network intelligence | ML-based congestion prediction             |
| Resource allocation  | Dynamic resource scheduling                |
| Network slicing      | Slice-aware resource management            |
| Edge computing       | Edge workload placement                    |
| Reliability          | Failure detection and recovery             |
| Security             | Telemetry authentication and authorization |
| Observability        | Distributed tracing and dashboards         |
| Experimentation      | Reproducible performance benchmarks        |

These are research directions, not claims that every capability is currently implemented.

---

## 🗺 11 — Development Roadmap

```mermaid
flowchart LR
    A["Phase 01<br/>Simulation Foundation"]
    B["Phase 02<br/>Telemetry Pipeline"]
    C["Phase 03<br/>Control Plane"]
    D["Phase 04<br/>Monitoring Interface"]
    E["Phase 05<br/>Intelligent Analytics"]
    F["Phase 06<br/>Advanced Research"]

    A --> B --> C --> D --> E --> F

    classDef done fill:#14532D,stroke:#4ADE80,color:#FFFFFF
    classDef active fill:#1E3A8A,stroke:#60A5FA,color:#FFFFFF
    classDef future fill:#3F3F46,stroke:#A1A1AA,color:#FFFFFF

    class A done
    class B,C,D active
    class E,F future
```

| Phase | Objective                             | Status                 |
| ----- | ------------------------------------- | ---------------------- |
| 01    | Python simulation foundation          | Implemented baseline   |
| 02    | Telemetry event pipeline              | Initial implementation |
| 03    | Java control plane                    | Initial implementation |
| 04    | Web monitoring dashboard              | Initial implementation |
| 05    | Advanced ML-based intelligence        | Planned                |
| 06    | Advanced network research experiments | Planned                |

*Status labels describe repository scope, not independently verified production readiness.*

---

## 🔐 12 — Security & Reliability Considerations

Security and reliability are important design considerations for any network-management platform.

Current development priorities include:

- Environment-based configuration.
- Separation of application and infrastructure services.
- Structured telemetry contracts.
- Database persistence.
- Explicit service boundaries.
- Input validation.
- Automated testing.

### Current Limitations

This is a local research prototype. It should not be deployed as a production network-management system without additional engineering.

Production hardening would require:

- Authentication and role-based authorization.
- Secure Kafka configuration.
- Database access controls and secret management.
- TLS and secure service-to-service communication.
- Idempotent event ingestion.
- Retry and dead-letter handling.
- High availability and disaster recovery.
- Load, resilience, and security testing.
- Production observability and alerting.

See [`docs/security.md`](docs/security.md) and [`docs/operations.md`](docs/operations.md).

---

## 📊 13 — Testing Strategy

Testing is organized around the responsibilities of individual modules.

| Layer         | Testing Focus                            |
| ------------- | ---------------------------------------- |
| Simulator     | Deterministic simulation behaviour       |
| Analytics     | Metric evaluation and calculations       |
| Control plane | Application and API behaviour            |
| Database      | Persistence and schema compatibility     |
| Messaging     | Kafka producer-consumer integration      |
| Frontend      | Dashboard rendering and API connectivity |
| System        | End-to-end service communication         |

### Test Commands

```powershell
python -m pytest apps/simulator/tests -v

python -m pytest apps/intelligence/tests -v
```

Java tests:

```powershell
cd apps/control-plane

.\mvnw.cmd test
```

If the Maven wrapper is not included, use an installed Maven distribution:

```powershell
mvn test
```

**Validation note:** Test files are included in the repository, but successful end-to-end validation of every service should be established separately before claiming complete system verification.

---

## 📚 14 — Documentation

Additional technical documentation is available in the `docs/` directory.

| Document                                             | Description                         |
| ---------------------------------------------------- | ----------------------------------- |
| [Architecture](docs/architecture.md)                 | System components and architecture  |
| [Operations](docs/operations.md)                     | Local operation and troubleshooting |
| [Research Methodology](docs/research-methodology.md) | Research and experiment approach    |
| [Security](docs/security.md)                         | Security considerations             |

---

## ⚖ 15 — Scope & Limitations

ORION 6G is an experimental software platform.

It currently does not claim to provide:

- A physical 6G radio access network.
- Real over-the-air transmission.
- Commercial telecom-grade network slicing.
- 3GPP standards compliance.
- Production-scale distributed infrastructure.
- Validated real-world network performance.
- A trained, production-ready autonomous network intelligence system.

Simulation results are software-generated observations and must not be presented as real telecommunications measurements.

---

## 🌌 16 — Long-Term Vision

The long-term vision of ORION 6G is to evolve into an extensible research environment for intelligent network operations.

Potential future capabilities include:

- Multi-cell simulation experiments.
- AI-assisted network optimization.
- Predictive congestion management.
- Network slicing experiments.
- Edge intelligence integration.
- Automated fault analysis.
- Reproducible research benchmarks.
- Advanced telemetry visualization.

The objective is to build a transparent engineering platform where network behaviour can be simulated, measured, analyzed, and improved through repeatable experiments.

---

## 👩‍💻 17 — Author

**Akanksha Deshmukh**

Software Engineer | Backend Development | Python | Java | AI/ML

- GitHub: [@akankshad1712](https://github.com/akankshad1712)
- LinkedIn: [Akanksha Deshmukh](https://www.linkedin.com/in/akanksha-deshmukh-26210b244)

---

## 📄 18 — License

This project is distributed under the MIT License.

See the [`LICENSE`](LICENSE) file for details.

---

\<p align="center">   \<strong>◈ ORION 6G\</strong>   \<br/>   \<em>Engineering the foundations of intelligent network research.\</em>   \<br/>\<br/>   \<sub>SIMULATE · OBSERVE · ANALYSE · ORCHESTRATE · EVOLVE\</sub> \</p>
