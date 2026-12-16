# Java control plane — planned implementation

Target: Java 21, Spring Boot 3.x, Maven, Spring Web, Validation, Spring Data JPA, Flyway, PostgreSQL, Spring Security.

Initial bounded contexts:
- `experiment`: scenario and experiment lifecycle
- `decision`: decision state machine
- `policy`: safety constraints and approvals
- `orchestration`: simulator adapter, verification and compensation
- `audit`: append-only audit events

Implementation order:
1. Build experiment CRUD and lifecycle.
2. Add database migrations and optimistic locking.
3. Implement decision state transitions.
4. Add idempotent execution endpoint.
5. Add policy validation and audit.
6. Add simulator adapter.
7. Add integration and concurrency tests.

Do not add Kafka, Kubernetes or a microservice fleet before the modular control-plane vertical slice works.
