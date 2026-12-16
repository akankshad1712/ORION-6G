# Failure model

ORION explicitly tests:
- duplicate events
- delayed and out-of-order telemetry
- consumer restart
- database unavailability
- inference timeout
- stale configuration version
- invalid optimizer output
- simulated execution failure

For each fault record: injection method, expected invariant, observed behaviour, recovery action, recovery time and residual limitation.
