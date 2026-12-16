# Decision state machine

```mermaid
stateDiagram-v2
  [*] --> PROPOSED
  PROPOSED --> VALIDATING
  VALIDATING --> REJECTED
  VALIDATING --> APPROVED
  APPROVED --> EXECUTING
  EXECUTING --> VERIFYING
  VERIFYING --> SUCCEEDED
  VERIFYING --> COMPENSATING
  COMPENSATING --> ROLLED_BACK
  EXECUTING --> FAILED
```

Terminal states: REJECTED, SUCCEEDED, ROLLED_BACK, FAILED.
All transitions require an actor/service identity, timestamp, correlation ID and reason.
