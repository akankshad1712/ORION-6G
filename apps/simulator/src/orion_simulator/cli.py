import argparse
import json
from pathlib import Path

from .engine import generate_metrics, write_jsonl


def main() -> None:
    parser = argparse.ArgumentParser(description="ORION 6G deterministic scenario generator")
    parser.add_argument("--scenario", required=True, help="Path to scenario JSON")
    parser.add_argument("--out", required=True, help="Output JSONL path")
    args = parser.parse_args()

    config = json.loads(Path(args.scenario).read_text(encoding="utf-8"))
    records = generate_metrics(
        experiment_id=config["experiment_id"],
        scenario=config["scenario"],
        seed=int(config["seed"]),
        steps=int(config["steps"]),
        cells=int(config["cells"]),
    )
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    count = write_jsonl(records, str(output))
    print(f"Generated {count} records at {output}")


if __name__ == "__main__":
    main()
