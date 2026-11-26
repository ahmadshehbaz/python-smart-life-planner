from typing import Dict
from models.destination import Destination
from models.trip import CostBreakdown
from utils.calculations import ceil_div, round_currency


class TripCostCalculator:
    """
    Calculates full trip costs using documented multipliers and formulas:
    - Transportation = base_transport * transport_multiplier * travellers
    - Required rooms = ceil(travellers / room_capacity)
    - Accommodation = base_room_cost * accommodation_multiplier * rooms * nights (0 if nights == 0)
    - Food = base_food * category_multiplier * travellers * days
    - Activities = base_activities * category_multiplier * travellers * days
    - Miscellaneous = base_misc * category_multiplier
    - Emergency Allowance = subtotal * emergency_pct
    """

    CATEGORY_MULTIPLIERS: Dict[str, float] = {
        "Budget": 0.85,
        "Standard": 1.00,
        "Premium": 1.35,
    }

    TRANSPORT_MULTIPLIERS: Dict[str, float] = {
        "Bus": 0.85,
        "Train": 0.90,
        "Shared Van": 1.00,
        "Private Car": 1.45,
        "4x4 Jeep": 1.60,
        "Air + Jeep": 2.40,
    }

    ACCOMMODATION_MULTIPLIERS: Dict[str, float] = {
        "Guest House": 0.75,
        "Standard Hotel": 1.00,
        "Resort": 1.55,
    }

    DEFAULT_EMERGENCY_PCT = 0.10

    @classmethod
    def calculate(
        cls,
        destination: Destination,
        travellers: int,
        days: int,
        nights: int,
        travel_category: str = "Standard",
        transport_pref: str = "Shared Van",
        accommodation_pref: str = "Standard Hotel",
        emergency_pct: float = DEFAULT_EMERGENCY_PCT,
    ) -> CostBreakdown:
        if travellers < 1:
            raise ValueError("Travellers must be at least 1.")
        if days < 1:
            raise ValueError("Days must be at least 1.")
        if nights < 0 or nights > days:
            raise ValueError("Nights must be between 0 and days.")
        if emergency_pct < 0:
            raise ValueError("Emergency percentage cannot be negative.")

        cat_mult = cls.CATEGORY_MULTIPLIERS.get(travel_category, 1.0)
        trans_mult = cls.TRANSPORT_MULTIPLIERS.get(transport_pref, 1.0)
        acc_mult = cls.ACCOMMODATION_MULTIPLIERS.get(accommodation_pref, 1.0)

        transportation = round_currency(destination.transport_cost_per_person * trans_mult * travellers)
        required_rooms = 0 if nights == 0 else ceil_div(travellers, destination.room_capacity)
        accommodation = (
            0.0
            if nights == 0
            else round_currency(destination.accommodation_per_room_night * acc_mult * required_rooms * nights)
        )
        food = round_currency(destination.food_per_person_day * cat_mult * travellers * days)
        activities = round_currency(destination.activities_per_person_day * cat_mult * travellers * days)
        miscellaneous = round_currency(destination.misc_fixed * cat_mult)

        subtotal = round_currency(transportation + accommodation + food + activities + miscellaneous)
        emergency_allowance = round_currency(subtotal * emergency_pct)
        total_cost = round_currency(subtotal + emergency_allowance)
        cost_per_person = round_currency(total_cost / travellers)

        return CostBreakdown(
            transportation=transportation,
            required_rooms=required_rooms,
            accommodation=accommodation,
            food=food,
            activities=activities,
            miscellaneous=miscellaneous,
            subtotal=subtotal,
            emergency_allowance=emergency_allowance,
            total_cost=total_cost,
            cost_per_person=cost_per_person,
        )