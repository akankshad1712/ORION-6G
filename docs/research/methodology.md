# Research methodology

## Experimental protocol

1. Freeze scenario JSON, simulator version, random seed and source commit.
2. Generate the dataset once and calculate a SHA-256 checksum.
3. Separate training, validation and test scenarios; avoid random row splitting where temporal leakage is possible.
4. Compare each proposed method with a simple baseline.
5. Repeat each experiment across at least 10 seeds before drawing conclusions.
6. Report mean, standard deviation and confidence intervals where appropriate.
7. Run ablations: remove forecasting, safety constraints and fairness terms individually.
8. Record failed runs and deviations from protocol.

## Required result metadata

- experiment_id
- scenario name and version
- seed
- git commit
- Python and dependency versions
- dataset checksum
- model version and hyperparameters
- baseline and proposed policy identifiers
- metrics and run status

## Metrics

Forecasting: MAE, RMSE.
Detection: precision, recall, F1, PR-AUC, false-positive rate.
Network: throughput, latency percentiles, packet loss, utilization.
Fairness: Jain's fairness index.
Control: action rejection rate, constraint violation rate, execution success rate, recovery time.

## Statistical caution

Do not claim improvement based on one seed or a single test run. Predefine primary metrics and avoid selecting only favorable results.
