from orion_intelligence.evaluate import analyse

def test_congestion_baseline():
    rows = [{"cellId":"cell-1","throughputMbps":10,"latencyMs":50,"packetLossPct":1,"utilizationPct":90}]
    result = analyse(rows)
    assert result[0]["congestionCandidate"] is True
    assert result[0]["samples"] == 1
