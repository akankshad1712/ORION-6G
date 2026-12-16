# Local development — Windows 11 / 8 GB RAM

## Recommended sequence

1. Install Python 3.11+ and Git.
2. Run simulator and intelligence in separate virtual environments.
3. Keep generated datasets to a few hundred or few thousand rows while developing.
4. Add Java 21/Maven after the Python vertical slice works.
5. Add PostgreSQL locally or as one container.
6. Add Kafka only after event contracts and consumer tests exist.
7. Run monitoring and web UI selectively.

## PowerShell simulator setup

```powershell
cd apps/simulator
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
python -m orion_simulator.cli --scenario ../../experiments/configs/baseline.json --out ../../experiments/results/baseline.jsonl
```

## PowerShell evaluation setup

```powershell
cd ../intelligence
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
python -m orion_intelligence.evaluate --input ../../experiments/results/baseline.jsonl
```

## Memory guidance

- Do not start Kafka, PostgreSQL, Java, frontend and notebooks all at once.
- Prefer one local database process and small event batches.
- Close unused IDEs/browser tabs during tests.
- Use cloud GPU only for experiments that genuinely need acceleration.
