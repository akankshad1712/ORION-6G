# Research methodology

## Research question
Can telemetry-driven, safety-constrained decisions improve simulated network resource outcomes compared with transparent reactive baselines?

## Hypotheses
- H1: utilization and latency together identify congestion candidates more usefully than utilization alone.
- H2: predictive signals may provide earlier warning, but must be evaluated on held-out scenarios.
- H3: idempotent ingestion prevents duplicate event IDs from inflating stored telemetry counts.

## Protocol
1. Fix scenario parameters and random seed.
2. Run baseline and congestion scenarios independently.
3. Save raw JSONL and record commit hash, seed, timestamp and configuration.
4. Compare per-cell throughput, latency, loss and utilization.
5. Repeat with multiple seeds before making claims.
6. Publish failures and limitations alongside positive results.

## Important
Synthetic data validates software behavior, not radio propagation, real user experience, or live network performance.
