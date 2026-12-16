# System design and architectural boundaries

## Service ownership

| Component | Owns | Must not own |
|---|---|---|
| Simulator (Python) | Scenario state and synthetic observations | Durable control-plane authorization |
| Intelligence (Python) | Features, model artifacts, inference | Direct execution of network actions |
| Control plane (Java) | Experiment lifecycle, decision state, orchestration | ML model internals |
| PostgreSQL | Durable metadata and workflow state | Cross-service hidden coupling |
| Event bus (later) | Distribution and buffering | Authoritative business state |

## Decision lifecycle

PROPOSED -> VALIDATING -> REJECTED
PROPOSED -> VALIDATING -> APPROVED -> EXECUTING -> VERIFYING -> SUCCEEDED
VERIFYING -> COMPENSATING -> ROLLED_BACK
Any terminal state must be auditable.

## Safety invariants

1. A decision must reference the configuration version it was computed against.
2. A stale decision cannot execute.
3. Every action is bounded by a policy.
4. Every execution request has an idempotency key.
5. Execution is limited to the simulator adapter.
6. Verification failure triggers compensation or an explicit FAILED state.
7. Every transition is recorded.

## Reliability semantics

The event pipeline should assume at-least-once delivery. Consumers must be idempotent. Retries must be bounded, use backoff and distinguish transient from permanent errors. Dead-letter records must preserve the original event and failure reason.
