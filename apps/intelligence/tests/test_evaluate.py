from orion_intelligence.evaluate import summarize


def test_summary_calculates_metrics():
    sample = [{
        "cell_id": "cell-001",
        "throughput_mbps": 100.0,
        "latency_ms": 20.0,
        "packet_loss_pct": 0.5,
        "resource_utilization_pct": 60.0,
    }]
    result = summarize(sample)
    assert result["record_count"] == 1
    assert result["cells"]["cell-001"]["mean_latency_ms"] == 20.0
