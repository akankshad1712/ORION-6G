# ADR-0001: Hybrid Java/Python service boundary

- Status: Accepted
- Decision: Python owns simulation and ML; Java owns control-plane workflows and orchestration.
- Rationale: Python has a strong scientific ecosystem; Java provides a disciplined service/control-plane implementation.
- Consequences: Cross-language interaction requires versioned HTTP/event contracts, schema compatibility tests and explicit ownership. Avoid shared internal tables.
