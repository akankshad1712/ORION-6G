$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "../apps/simulator")
py -3.11 -m venv .venv
& ./.venv/Scripts/Activate.ps1
python -m pip install -e .
python -m orion_simulator.cli --cells 3 --steps 60 --scenario baseline --out ../../telemetry.jsonl
