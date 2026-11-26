def test_optimizer_finds_cheaper_destination_and_alternatives(temp_env):
    planner = temp_env["planner"]
    # Hunza for 2 pax, 3D/2N Standard is expensive (~96,250 PKR), while Lahore (~33,880 PKR) fits 45,000 PKR
    plan = planner.create_trip_plan(
        available_budget=45000,
        travellers=2,
        destination_name="Hunza",
        departure_city="Islamabad",
        days=3,
        nights=2,
        destination_type="Any",
    )
    assert plan.feasibility_status == "Over Budget"
    analysis = planner.get_optimization_options(plan)
    assert analysis["any_affordable_found"] is True
    for alt in analysis["alternatives"]:
        assert alt.total_cost <= plan.available_budget
    assert any(alt.destination_name == "Lahore" for alt in analysis["alternatives"])


def test_optimizer_handles_budget_unaffordable_for_even_one_person(temp_env):
    planner = temp_env["planner"]
    plan = planner.create_trip_plan(
        available_budget=1500,
        travellers=2,
        destination_name="Hunza",
        departure_city="Lahore",
        days=3,
        nights=2,
    )
    analysis = planner.get_optimization_options(plan)
    assert analysis["any_affordable_found"] is False
    assert analysis["alternatives"] == []
    assert analysis["increase_budget"]["additional_budget_needed"] > 0