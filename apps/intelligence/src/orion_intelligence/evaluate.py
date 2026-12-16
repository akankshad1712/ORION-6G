import argparse, json
from collections import defaultdict
from pathlib import Path

def analyse(events):
    grouped = defaultdict(list)
    for event in events:
        grouped[event["cellId"]].append(event)
    result = []
    for cell_id, rows in sorted(grouped.items()):
        n = len(rows)
        avg = lambda key: round(sum(float(r[key]) for r in rows) / n, 3)
        utilization = avg("utilizationPct")
        result.append({
            "cellId": cell_id,
            "samples": n,
            "avgThroughputMbps": avg("throughputMbps"),
            "avgLatencyMs": avg("latencyMs"),
            "avgPacketLossPct": avg("packetLossPct"),
            "avgUtilizationPct": utilization,
            "congestionCandidate": utilization >= 80.0
        })
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    events = [json.loads(line) for line in Path(args.input).read_text(encoding="utf-8").splitlines() if line.strip()]
    print(json.dumps(analyse(events), indent=2))

if __name__ == "__main__":
    main()
