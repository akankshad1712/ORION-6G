# Data flow

1. Scenario JSON is validated and assigned a version.
2. Simulator produces deterministic per-cell observations.
3. Telemetry adapter validates event schema and assigns correlation metadata.
4. Event stream (future Kafka integration) distributes events.
5. Intelligence service extracts features and generates model outputs.
6. Decision engine creates candidate actions and objective scores.
7. Safety gate checks freshness, bounds, fairness and policy.
8. Java control plane records approval and executes only through the simulator adapter.
9. Verification compares observed outcome with expected bounds.
10. Experiment result and audit metadata are persisted.
