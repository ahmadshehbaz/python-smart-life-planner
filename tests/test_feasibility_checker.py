from services.feasibility_checker import TripFeasibilityChecker


def test_feasibility_exact_and_one_rupee_boundaries():
    exact = TripFeasibilityChecker.check(available_budget=50000, total_cost=50000)
    assert exact.status == "Exactly Within Budget"
    assert exact.is_affordable is True
    assert exact.difference == 0.0

    one_above = TripFeasibilityChecker.check(available_budget=50001, total_cost=50000)
    assert one_above.status == "Within Budget"
    assert one_above.is_affordable is True
    assert one_above.difference == 1.0

    one_below = TripFeasibilityChecker.check(available_budget=49999, total_cost=50000)
    assert one_below.status == "Over Budget"
    assert one_below.is_affordable is False
    assert one_below.difference == -1.0


def test_emergency_allowance_pushes_trip_over_budget():
    res = TripFeasibilityChecker.check(
        available_budget=46000,
        total_cost=49500,
        subtotal=45000,
        emergency_allowance=4500,
    )
    assert res.status == "Over Budget"
    assert "emergency allowance" in res.explanation.lower()