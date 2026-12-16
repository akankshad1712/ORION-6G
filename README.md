<div align="center">

# ◈ ORION 6G
### AI-Native RAN Intelligence · Digital Twin · Safe Network Orchestration

**A research-grade, cloud-native software platform for reproducible AI-RAN experimentation**

[![Architecture](https://img.shields.io/badge/Architecture-Distributed-6C63FF?style=for-the-badge)](#-system-architecture)
[![Research](https://img.shields.io/badge/Focus-AI--RAN-00A896?style=for-the-badge)](#-research-program)
[![Runtime](https://img.shields.io/badge/Runtime-CPU--First-2563EB?style=for-the-badge)](#-resource-aware-development)
[![Status](https://img.shields.io/badge/Status-Research%20Prototype-F59E0B?style=for-the-badge)](#-project-status)

*From network telemetry to explainable, safety-constrained decisions — with every experiment reproducible.*

</div>

---

## ◈ The vision

ORION 6G is an ambitious research and engineering platform that investigates how AI-assisted intelligence can improve decision-making in simulated Radio Access Networks (RANs).

It combines a deterministic network digital twin, distributed telemetry, machine-learning inference, constrained optimization, a policy safety gate, and a Java orchestration control plane. The system is designed to study the **performance–reliability–fairness trade-off** rather than simply produce a dashboard.

> **Research question:** Can a predictive, safety-constrained orchestration loop improve resource-allocation outcomes over conventional baselines under changing traffic and imperfect telemetry?

ORION is a **software research testbed**. It does not transmit radio signals, control operator infrastructure, or claim standards certification.

## ✦ Why this is different

| Dimension | Typical portfolio demo | ORION 6G research direction |
|---|---|---|
| Network environment | Static sample data | Seeded, multi-cell digital-twin scenarios |
| Intelligence | One classifier | Prediction + anomaly detection + constrained decisioning |
| Decisions | Display recommendations | Validate, approve, simulate, verify and compensate |
| Distributed systems | Single API | Event contracts, idempotency, replay and failure handling |
| Evaluation | Screenshot/demo | Baselines, repeated trials, confidence intervals and ablations |
| Governance | Basic login | Policy checks, stale-state rejection and audit trail |
| Research quality | Unrepeatable notebook | Versioned scenarios, seeds, code commit and experiment protocol |

## ◈ Research program

The repository is organized around three falsifiable experiments.

| Experiment | Research question | Baselines | Measures |
|---|---|---|---|
| **R1 — Predictive intelligence** | Does forecasting provide earlier congestion warning than reactive thresholds? | Fixed threshold, moving average | MAE/RMSE, precision, recall, lead time, false alarms |
| **R2 — Resource allocation** | Can a constrained policy improve the throughput/latency/fairness trade-off? | Round-robin, proportional-fair-inspired heuristic | Throughput, latency, packet loss, Jain fairness |
| **R3 — Safe orchestration** | Do validation, version checks and rollback reduce unsafe or failed actions? | Direct simulated action, policy-gated action | Rejection rate, failed actions, recovery time, violations |

**No result is pre-claimed.** Results belong in `experiments/results/` only after running the documented protocol.

## ◈ System architecture

```mermaid
flowchart TB
  subgraph TWIN["01 · DIGITAL TWIN — Python"]
    SC["Scenario Registry"]
    SIM["Multi-cell / UE Simulator"]
    TRAF["Traffic & Channel Abstractions"]
    SC --> SIM --> TRAF
  end

  subgraph DATA["02 · DISTRIBUTED TELEMETRY"]
    AD["Telemetry Adapter"]
    BUS[("Event Bus · Kafka extension")]
    PROC["Event Validation / Deduplication"]
    AD --> BUS --> PROC
  end

  subgraph AI["03 · NETWORK INTELLIGENCE — Python"]
    FE["Feature Pipeline"]
    AN["Anomaly Detection"]
    FC["Congestion Forecasting"]
    FE --> AN
    FE --> FC
  end

  subgraph DEC["04 · DECISION INTELLIGENCE"]
    OPT["Candidate Policy / Optimizer"]
    SAFE["Safety & Fairness Gate"]
    OPT --> SAFE
  end

  subgraph CTRL["05 · CONTROL PLANE — Java / Spring Boot"]
    API["Experiment & Policy API"]
    EXEC["Simulation Execution Adapter"]
    VERIFY["Outcome Verification / Compensation"]
    API --> EXEC --> VERIFY
  end

  subgraph GOV["06 · GOVERNANCE & OBSERVABILITY"]
    DB[("PostgreSQL")]
    AUD["Decision / Audit History"]
    OBS["Metrics · Logs · Traces"]
  end

  TWIN --> AD
  PROC --> FE
  AN --> OPT
  FC --> OPT
  SAFE --> API
  VERIFY --> TWIN
  PROC --> DB
  API --> DB
  SAFE --> AUD
  CTRL --> OBS
  AI --> OBS
```

### Architectural boundaries

- **Python owns** simulation, feature engineering, model training/inference and research evaluation.
- **Java owns** experiment lifecycle, policy workflows, execution state, audit and orchestration boundaries.
- **PostgreSQL owns** durable experiment/control-plane state.
- **Event contracts own** cross-language compatibility. Services must not reach into each other's private tables.
- **The safety gate owns** permission to execute a proposed action in the simulator. AI output is never executable authority.

## ✦ Principal-architecture concerns

The project deliberately explores concerns associated with large distributed systems. These are architecture and research goals—not a claim that a solo project confers a Principal Engineer title.

| Concern | ORION design |
|---|---|
| Fault isolation | Bounded queues, timeouts, circuit-breaker-ready adapters |
| Delivery semantics | At-least-once event flow + idempotent effects |
| State concurrency | Versioned configurations and optimistic locking |
| Decision safety | Freshness, bounds, fairness and policy validation |
| Recoverability | Execution state machine, verification and compensation |
| Reproducibility | Scenario version, seed, dataset hash, model version, Git SHA |
| Multi-tenancy | Tenant boundary in domain model; enable after single-tenant validation |
| Operability | SLO proposals, structured logs, metrics, traces and runbooks |
| Security | OIDC/RBAC design, least privilege, secret hygiene |
| Cost control | CPU-first profiles, bounded simulation and optional cloud acceleration |

## ◈ Repository map

```text
ORION-6G/
├── apps/
│   ├── simulator/             # Python deterministic RAN-like simulator
│   ├── intelligence/          # ML features, baselines, evaluation
│   ├── control-plane/         # Java/Spring Boot orchestration service
│   └── web/                   # Future Next.js research console
├── contracts/
│   ├── events/                # Versioned event schemas
│   └── api/                   # API contracts
├── database/
│   └── migrations/            # PostgreSQL migrations
├── docs/
│   ├── architecture/          # ADRs, trust boundaries, failure model
│   ├── research/              # Hypotheses and methodology
│   ├── security/              # Threat model
│   └── operations/            # Runbooks and SLOs
├── experiments/
│   ├── configs/               # Reproducible scenarios
│   ├── scripts/               # Run and compare experiments
│   └── results/               # Generated results (not fabricated)
├── infrastructure/
│   ├── compose/               # Lightweight local profile
│   └── monitoring/            # Prometheus configuration
├── tests/
│   ├── contract/
│   ├── integration/
│   └── research/
└── scripts/                   # Windows / cross-platform helpers
```

## ◈ Quick start — Windows 11 / 8 GB RAM

ORION is intentionally **CPU-first**. The initial prototype requires no NVIDIA GPU, radio hardware, Kubernetes cluster or paid cloud account.

### Prerequisites

- Python 3.11+
- Git
- Optional: Java 21 + Maven for the control-plane module
- Optional: Docker Desktop / WSL2 for later infrastructure modules

### Run the simulator

PowerShell:

```powershell
cd apps/simulator
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
python -m orion_simulator.cli --scenario ../../experiments/configs/baseline.json --out ../../experiments/results/baseline.jsonl
```

### Run the baseline evaluation

```powershell
cd ../intelligence
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
python -m orion_intelligence.evaluate --input ../../experiments/results/baseline.jsonl
```

### Run tests

```powershell
pytest
```

See [`docs/operations/local-development.md`](docs/operations/local-development.md) for memory-aware setup.

## ◈ Research methodology

1. **Freeze the scenario.** Record topology, traffic profile, seed and simulator version.
2. **Define baselines first.** Implement simple, explainable policies before AI.
3. **Split data correctly.** Avoid temporal leakage; keep evaluation scenarios unseen.
4. **Repeat trials.** Use multiple seeds and report distributions, not one lucky run.
5. **Ablate components.** Remove forecasting, safety checks or fairness constraints and measure the difference.
6. **Report limitations.** Synthetic simulation is not evidence of live network performance.

### Proposed metrics

| Metric | Definition / interpretation |
|---|---|
| Throughput (Mbps) | Successfully served simulated traffic per cell |
| Latency (ms) | Simulated end-to-end delay proxy |
| Packet loss (%) | Fraction of offered packets not served |
| Jain fairness | \((\sum x_i)^2 / (n\sum x_i^2)\) |
| Forecast MAE | Mean absolute prediction error |
| Detection recall | Fraction of injected anomalies detected |
| False-positive rate | Fraction of normal samples flagged |
| Decision violation rate | Actions breaching declared constraints |
| Recovery time | Time from injected fault to verified recovery |

## ✦ Roadmap

| Phase | Scope | Exit evidence |
|---|---|---|
| P0 | Research foundation + simulator | Reproducible JSONL dataset |
| P1 | Intelligence baselines | Metrics report and held-out evaluation |
| P2 | Java control plane + persistence | Experiment lifecycle API |
| P3 | Event streaming | Duplicate/replay/failure tests |
| P4 | Constrained optimization | Baseline comparison |
| P5 | Safe orchestration | Rejection, verification and rollback tests |
| P6 | O-RAN/Sionna integration | Documented adapter and scoped experiment |
| P7 | Research release | Reproducible report, demo and release tag |

## ◈ NVIDIA / telecom research extensions

- **NVIDIA Sionna:** progressively replace or augment the lightweight abstraction with wireless channel, PHY or system-level simulation where the host environment supports it.
- **NVIDIA AI Aerial:** treat as an advanced integration target requiring compatible software, infrastructure and hardware; not a local prerequisite.
- **O-RAN concepts:** model RIC-inspired control loops and xApp/rApp-like application boundaries. Do not claim O-RAN conformance without implementing and validating the relevant specifications and interfaces.

Useful official resources:
- [NVIDIA Sionna](https://nvlabs.github.io/sionna/)
- [NVIDIA Aerial documentation](https://docs.nvidia.com/aerial/)
- [O-RAN Alliance](https://www.o-ran.org/)

## ◈ Engineering standards

- Keep API and event contracts versioned.
- Use UTC timestamps and explicit units in every metric.
- Never silently discard malformed telemetry.
- Never execute stale or unvalidated decisions.
- Make retries bounded and idempotent.
- Store experiment provenance with every result.
- Do not commit secrets, private datasets or generated virtual environments.
- Prefer small, measurable increments over a large untestable microservice fleet.

## ◈ Current project status

**Scaffold status:** initial research prototype and architecture scaffold. The simulator and baseline evaluation are implemented as the first runnable vertical slice. Java control plane, streaming infrastructure, web console, Sionna integration and production-grade security are planned extension points and must not be represented as completed.

---

<div align="center">

**ORION 6G · Research with evidence. Architecture with accountability.**

*Build the experiment. Measure the outcome. Publish the limitations.*

</div>
