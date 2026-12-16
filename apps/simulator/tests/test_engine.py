from orion_simulator.engine import generate_events

def test_event_count_and_shape():
    events = generate_events(cells=2, steps=4, seed=1)
    assert len(events) == 8
    assert events[0]["cellId"] == "cell-1"
    assert 0 <= events[0]["utilizationPct"] <= 100

def test_seed_is_deterministic():
    assert generate_events(1, 2, 7) == generate_events(1, 2, 7)
