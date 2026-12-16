$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "../apps/intelligence")
py -3.11 -m venv .venv
& ./.venv/Scripts/Activate.ps1
python -m pip install -e .
python -m orion_intelligence.evaluate --input ../../telemetry.jsonl
