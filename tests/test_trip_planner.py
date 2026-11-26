import pytest
from utils.validators import ValidationError


def test_dynamic_modification_cancel_vs_confirm(temp_env):
    planner = temp_env["planner"]
    original = planner.create_trip_plan(
        available_budget=100000,
        travellers=2,
        destination_name="Murree",
        departure_city="Lahore",
        days=3,
        nights=2,
    )
    orig_cost = original.breakdown["total_cost"]

    # Modify travellers and days in draft, then discard (do not assign back)
    draft, _ = planner.modify_trip_plan(original, {"travellers": 4, "days": 4, "nights": 3})
    assert draft.breakdown["total_cost"] > orig_cost
    # Original remains untouched
    assert original.travellers == 2
    assert original.breakdown["total_cost"] == orig_cost

    # Confirm draft and ensure persistence
    confirmed = planner.confirm_trip_plan(draft)
    assert confirmed.confirmed is True
    reloaded = planner.data_manager.load_trips()
    assert len(reloaded) == 1
    assert reloaded[0]["travellers"] == 4


def test_unknown_destination_raises_validation_error(temp_env):
    with pytest.raises(ValidationError):
        temp_env["planner"].create_trip_plan(
            available_budget=50000,
            travellers=2,
            destination_name="Atlantis",
            departure_city="Lahore",
            days=2,
            nights=1,
        )