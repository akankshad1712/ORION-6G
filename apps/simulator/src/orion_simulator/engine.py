from __future__ import annotations
from datetime import datetime, timezone, timedelta
import random
import uuid

def generate_events(cells: int = 3, steps: int = 60, seed: int = 17, scenario: str = "baseline"):
    if cells < 1 or steps < 1:
        raise ValueError("cells and steps must be positive")
    rng = random.Random(seed)
    start = datetime.now(timezone.utc).replace(microsecond=0)
    events = []
    for step in range(steps):
        for cell in range(1, cells + 1):
            phase = step / max(steps - 1, 1)
            load = 48 + 22 * phase + (cell * 4) + rng.uniform(-8, 8)
            if scenario == "congestion" and step > steps * 0.55:
                load += 22
            utilization = min(99.0, max(5.0, load))
            throughput = max(1.0, 120.0 * (utilization / 100.0) * (1.0 - max(0, utilization - 85) / 120))
            latency = max(5.0, 8.0 + utilization * 0.24 + max(0, utilization - 75) * 0.9 + rng.uniform(-2, 2))
            loss = min(20.0, max(0.0, (utilization - 82) * 0.18 + rng.uniform(0, 0.5)))
            events.append({
                "eventId": str(uuid.uuid5(uuid.NAMESPACE_DNS, f"orion:{seed}:{scenario}:{step}:{cell}")),
                "scenarioId": scenario,
                "cellId": f"cell-{cell}",
                "timestamp": (start + timedelta(seconds=step)).isoformat().replace("+00:00", "Z"),
                "throughputMbps": round(throughput, 3),
                "latencyMs": round(latency, 3),
                "packetLossPct": round(loss, 3),
                "utilizationPct": round(utilization, 3),
                "activeUes": int(8 + utilization * 0.7 + rng.randint(0, 8))
            })
    return events
