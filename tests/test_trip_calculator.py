from services.trip_calculator import TripCostCalculator


def test_trip_calculator_standard_multi_room(temp_env):
    murree = temp_env["planner"].get_destination("Murree")
    # 4 travellers, room capacity 3 -> 2 rooms required
    # Standard multipliers = 1.0 across the board
    # Transport: 3000 * 4 = 12000
    # Accommodation: 6000 * 2 * 2 nights = 24000
    # Food: 2000 * 4 * 3 days = 24000
    # Activities: 1000 * 4 * 3 days = 12000
    # Misc: 1000
    # Subtotal = 73000, Emergency (10%) = 7300, Total = 80300, Per person = 20075
    bd = TripCostCalculator.calculate(
        destination=murree,
        travellers=4,
        days=3,
        nights=2,
        travel_category="Standard",
        transport_pref="Shared Van",
        accommodation_pref="Standard Hotel",
    )
    assert bd.required_rooms == 2
    assert bd.transportation == 12000.0
    assert bd.accommodation == 24000.0
    assert bd.food == 24000.0
    assert bd.activities == 12000.0
    assert bd.miscellaneous == 1000.0
    assert bd.subtotal == 73000.0
    assert bd.emergency_allowance == 7300.0
    assert bd.total_cost == 80300.0
    assert bd.cost_per_person == 20075.0


def test_trip_calculator_zero_nights_has_zero_accommodation(temp_env):
    murree = temp_env["planner"].get_destination("Murree")
    bd = TripCostCalculator.calculate(
        destination=murree,
        travellers=2,
        days=1,
        nights=0,
    )
    assert bd.required_rooms == 0
    assert bd.accommodation == 0.0
    assert bd.total_cost > 0