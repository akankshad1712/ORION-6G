import argparse
import json
import statistics
from collections import defaultdict


def load_records(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def summarize(records: list[dict]) -> dict:
    if not records:
        raise ValueError("Input dataset is empty")
    by_cell = defaultdict(list)
    for record in records:
        by_cell[record["cell_id"]].append(record)

    summaries = {}
    for cell_id, items in sorted(by_cell.items()):
        summaries[cell_id] = {
            "samples": len(items),
            "mean_throughput_mbps": round(statistics.mean(x["throughput_mbps"] for x in items), 3),
            "mean_latency_ms": round(statistics.mean(x["latency_ms"] for x in items), 3),
            "mean_packet_loss_pct": round(statistics.mean(x["packet_loss_pct"] for x in items), 3),
            "mean_utilization_pct": round(statistics.mean(x["resource_utilization_pct"] for x in items), 3),
        }
    return {"record_count": len(records), "cells": summaries}


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize ORION simulator output")
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    print(json.dumps(summarize(load_records(args.input)), indent=2))


if __name__ == "__main__":
    main()
