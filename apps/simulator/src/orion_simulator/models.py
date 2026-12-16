from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True)
class CellMetric:
    event_id: str
    experiment_id: str
    cell_id: str
    observed_at: str
    sequence_number: int
    throughput_mbps: float
    latency_ms: float
    packet_loss_pct: float
    active_ues: int
    resource_utilization_pct: float
    scenario: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()
