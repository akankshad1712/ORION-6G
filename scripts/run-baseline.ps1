$ErrorActionPreference = "Stop"
Push-Location "$PSScriptRoot/../apps/simulator"
if (!(Test-Path ".venv")) { py -3.11 -m venv .venv }
& .\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m orion_simulator.cli --scenario ../../experiments/configs/baseline.json --out ../../experiments/results/baseline.jsonl
Pop-Location
Push-Location "$PSScriptRoot/../apps/intelligence"
if (!(Test-Path ".venv")) { py -3.11 -m venv .venv }
& .\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m orion_intelligence.evaluate --input ../../experiments/results/baseline.jsonl
Pop-Location
