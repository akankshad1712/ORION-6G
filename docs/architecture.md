# Architecture and design boundaries

## End-to-end flow

```mermaid
sequenceDiagram
    participant S as Simulator
    participant K as Kafka
    participant C as Control Plane
    participant P as PostgreSQL
    participant W as Web Console
    S->>K: Publish telemetry event
    K->>C: Consume event
    C->>P: Insert by eventId (idempotent key)
    W->>C: GET /api/v1/metrics
    C->>P: Query recent records
    P-->>C: Aggregates
    C-->>W: JSON response
```

## Key decisions

- **Python for simulation:** fast iteration and accessible scientific tooling.
- **Java for orchestration:** explicit service boundary and typed domain model.
- **Kafka for event transport:** decouples simulator production from ingestion.
- **PostgreSQL for durable state:** constraints and primary key enforce basic data integrity.
- **REST for dashboard queries:** simple request/response read model for the first iteration.

## Known limitations

The current consumer is intentionally small. Production-grade retries, dead-letter topics, schema registry, authentication, authorization, transactional outbox, backpressure, retention, and multi-broker resilience are not included. The `existsById` followed by `save` check is not a fully race-proof idempotency strategy under concurrent duplicate delivery; use PostgreSQL `INSERT ... ON CONFLICT DO NOTHING` for a hardened implementation.
