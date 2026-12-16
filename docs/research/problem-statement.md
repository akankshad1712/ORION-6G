# Research problem and hypotheses

## Problem

RAN resource-management decisions must balance throughput, latency, packet loss and fairness under non-stationary load. Reactive thresholds can be late; unconstrained learned policies can produce unsafe or unfair actions; distributed telemetry can be delayed, duplicated or incomplete.

## Primary research question

Can predictive intelligence combined with explicit safety constraints improve the performance/reliability/fairness trade-off over conventional policies in a reproducible simulated RAN environment?

## Hypotheses

- H1: Predictive congestion signals improve warning lead time over a fixed-threshold baseline at a controlled false-positive rate.
- H2: A constrained allocation policy improves at least one declared objective without violating predeclared latency/fairness/resource constraints.
- H3: Version checks, policy validation and execution verification reduce invalid or unsuccessful simulated actions under injected faults.

## Scope limitations

The initial simulator is an abstract workload/resource model, not a standards-accurate radio simulator. Findings must be described as simulation results. Sionna integration is a later research extension.
