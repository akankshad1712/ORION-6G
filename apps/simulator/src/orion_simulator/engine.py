import hashlib
import json
import random
from typing import Iterator

from .models import CellMetric


def stable_event_id(experiment_id: str, cell_id: str, sequence: int) -> str:
    raw = f"{experiment_id}:{cell_id}:{sequence}".encode()
    return hashlib.sha256(raw).hexdigest()


def generate_metrics(
    *,
    experiment_id: str,
    scenario: str,
    seed: int,
    steps: int = 120,
    cells: int = 3,
) -> Iterator[CellMetric]:
    """Generate deterministic RAN-like metrics; this is an abstraction, not a PHY simulator."""
    if steps <= 0 or cells <= 0:
        raise ValueError("steps and cells must be positive")
    if scenario not in {"baseline", "congestion", "telemetry_degradation"}:
        raise ValueError(f"Unsupported scenario: {scenario}")

    rng = random.Random(seed)
    for step in range(steps):
        for cell_index in range(cells):
            cell_id = f"cell-{cell_index + 1:03d}"
            offered_load = 0.45 + 0.25 * rng.random()
            if scenario == "congestion" and step >= steps // 3:
                offered_load = min(1.0, offered_load + 0.32)
            utilization = min(100.0, offered_load * 100.0)
            capacity = 180.0
            throughput = max(2.0, capacity * offered_load * (1.0 - max(0, offered_load - 0.82)))
            latency = 12.0 + 65.0 * max(0.0, offered_load - 0.55) + rng.uniform(-2.0, 2.0)
            loss = max(0.0, 0.2 + 8.0 * max(0.0, offered_load - 0.78) + rng.uniform(-0.1, 0.1))
            active_ues = int(18 + offered_load * 75 + rng.randint(-3, 3))

            if scenario == "telemetry_degradation" and step % 17 == 0:
                # Deliberately represent degraded observations with elevated latency.
                latency += 35.0

            yield CellMetric(
                event_id=stable_event_id(experiment_id, cell_id, step),
                experiment_id=experiment_id,
                cell_id=cell_id,
                observed_at=f"step-{step:05d}",
                sequence_number=step,
                throughput_mbps=round(throughput, 3),
                latency_ms=round(max(1.0, latency), 3),
                packet_loss_pct=round(min(100.0, loss), 3),
                active_ues=active_ues,
                resource_utilization_pct=round(utilization, 3),
                scenario=scenario,
            )


def write_jsonl(records: Iterator[CellMetric], output_path: str) -> int:
    count = 0
    with open(output_path, "w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record.to_dict(), separators=(",", ":")) + "\n")
            count += 1
    return count
