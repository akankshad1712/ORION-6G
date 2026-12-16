from orion_simulator.engine import generate_metrics


def test_same_seed_is_reproducible():
    kwargs = dict(experiment_id="exp-test", scenario="baseline", seed=42, steps=5, cells=2)
    first = [item.to_dict() for item in generate_metrics(**kwargs)]
    second = [item.to_dict() for item in generate_metrics(**kwargs)]
    assert first == second


def test_congestion_scenario_increases_late_utilization():
    records = list(generate_metrics(
        experiment_id="exp-c", scenario="congestion", seed=7, steps=60, cells=1
    ))
    early = sum(r.resource_utilization_pct for r in records[:15]) / 15
    late = sum(r.resource_utilization_pct for r in records[-15:]) / 15
    assert late > early


def test_invalid_scenario_rejected():
    try:
        list(generate_metrics(experiment_id="x", scenario="unknown", seed=1))
        assert False, "Expected ValueError"
    except ValueError:
        pass
