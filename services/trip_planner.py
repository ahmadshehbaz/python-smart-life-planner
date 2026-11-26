from collections import deque
from datetime import datetime
from typing import Dict, List, Optional, Any
from models.destination import Destination
from models.trip import TripPlan
from services.trip_calculator import TripCostCalculator
from services.feasibility_checker import TripFeasibilityChecker, FeasibilityResult
from services.trip_optimizer import TripOptimizer
from utils.data_manager import DataManager
from utils.validators import Validators, ValidationError


class TripPlanner:
    """Orchestrates trip creation, itinerary generation, dynamic modification, and persistence."""

    def __init__(self, data_manager: DataManager) -> None:
        self.data_manager = data_manager
        self.destinations, self.cost_disclaimer = self.data_manager.load_destinations()
        self._dest_map: Dict[str, Destination] = {d.name.lower(): d for d in self.destinations}
        self.saved_trips: List[TripPlan] = [
            TripPlan.from_dict(item) for item in self.data_manager.load_trips()
        ]
        # Collections deque to track recent planner actions
        self.activity_history: deque[str] = deque(maxlen=25)

    def get_destination(self, name: str) -> Destination:
        if not name or not name.strip():
            raise ValidationError("Destination name cannot be empty.")
        dest = self._dest_map.get(name.strip().lower())
        if not dest:
            available = ", ".join(sorted(d.name for d in self.destinations))
            raise ValidationError(f"Unknown destination '{name}'. Available destinations: {available}.")
        return dest

    def list_destinations(self, dest_type: str = "Any") -> List[Destination]:
        if dest_type == "Any":
            return list(self.destinations)
        return [d for d in self.destinations if d.category.lower() == dest_type.lower()]

    def create_trip_plan(
        self,
        available_budget: object,
        travellers: object,
        destination_name: str,
        departure_city: str,
        days: object,
        nights: object,
        travel_category: str = "Standard",
        transport_pref: str = "Shared Van",
        accommodation_pref: str = "Standard Hotel",
        destination_type: str = "Any",
        emergency_pct: float = 0.10,
    ) -> TripPlan:
        budget_val = Validators.validate_positive_float(available_budget, "Available budget")
        travellers_val = Validators.validate_travellers(travellers)
        days_val, nights_val = Validators.validate_days_and_nights(days, nights)
        dep_city = Validators.validate_non_empty_text(departure_city, "Departure city")
        dest_type_val = Validators.validate_choice(
            destination_type, Validators.VALID_DESTINATION_TYPES, "Destination type"
        )
        cat_val = Validators.validate_choice(travel_category, Validators.VALID_CATEGORIES, "Travel category")
        trans_val = Validators.validate_choice(transport_pref, Validators.VALID_TRANSPORT, "Transportation preference")
        acc_val = Validators.validate_choice(
            accommodation_pref, Validators.VALID_ACCOMMODATION, "Accommodation preference"
        )

        dest = self.get_destination(destination_name)

        trip_id = f"TRIP-{datetime.now().strftime('%Y%m%d%H%M%S%f')[:18]}"
        plan = TripPlan(
            trip_id=trip_id,
            departure_city=dep_city,
            destination_name=dest.name,
            destination_type=dest_type_val,
            available_budget=budget_val,
            travellers=travellers_val,
            days=days_val,
            nights=nights_val,
            travel_category=cat_val,
            transport_pref=trans_val,
            accommodation_pref=acc_val,
            emergency_pct=emergency_pct,
        )
        self.recalculate_plan(plan)
        self.activity_history.append(f"Created draft trip {plan.trip_id} to {dest.name}")
        return plan

    def recalculate_plan(self, plan: TripPlan) -> FeasibilityResult:
        dest = self.get_destination(plan.destination_name)
        breakdown = TripCostCalculator.calculate(
            destination=dest,
            travellers=plan.travellers,
            days=plan.days,
            nights=plan.nights,
            travel_category=plan.travel_category,
            transport_pref=plan.transport_pref,
            accommodation_pref=plan.accommodation_pref,
            emergency_pct=plan.emergency_pct,
        )
        plan.breakdown = breakdown._asdict()
        feasibility = TripFeasibilityChecker.check(
            available_budget=plan.available_budget,
            total_cost=breakdown.total_cost,
            subtotal=breakdown.subtotal,
            emergency_allowance=breakdown.emergency_allowance,
        )
        plan.feasibility_status = feasibility.status
        plan.budget_difference = feasibility.difference
        plan.itinerary = self.generate_itinerary(plan, dest)
        return feasibility

    def modify_trip_plan(
        self,
        original_plan: TripPlan,
        updates: Dict[str, Any],
    ) -> tuple[TripPlan, FeasibilityResult]:
        """Returns a modified draft clone without mutating original_plan until confirmed."""
        draft = original_plan.clone()
        draft.confirmed = False

        if "available_budget" in updates:
            draft.available_budget = Validators.validate_positive_float(
                updates["available_budget"], "Available budget"
            )
        if "travellers" in updates:
            draft.travellers = Validators.validate_travellers(updates["travellers"])

        new_days = updates.get("days", draft.days)
        new_nights = updates.get("nights", draft.nights)
        if "days" in updates or "nights" in updates:
            draft.days, draft.nights = Validators.validate_days_and_nights(new_days, new_nights)

        if "destination_name" in updates:
            dest = self.get_destination(updates["destination_name"])
            draft.destination_name = dest.name
        if "travel_category" in updates:
            draft.travel_category = Validators.validate_choice(
                updates["travel_category"], Validators.VALID_CATEGORIES, "Travel category"
            )
        if "transport_pref" in updates:
            draft.transport_pref = Validators.validate_choice(
                updates["transport_pref"], Validators.VALID_TRANSPORT, "Transportation preference"
            )
        if "accommodation_pref" in updates:
            draft.accommodation_pref = Validators.validate_choice(
                updates["accommodation_pref"], Validators.VALID_ACCOMMODATION, "Accommodation preference"
            )

        feasibility = self.recalculate_plan(draft)
        self.activity_history.append(f"Prepared draft modification for {draft.trip_id}")
        return draft, feasibility

    def confirm_trip_plan(self, plan: TripPlan) -> TripPlan:
        self.recalculate_plan(plan)
        plan.confirmed = True
        existing_idx = next(
            (i for i, t in enumerate(self.saved_trips) if t.trip_id == plan.trip_id),
            None,
        )
        if existing_idx is not None:
            self.saved_trips[existing_idx] = plan
        else:
            self.saved_trips.append(plan)

        self.data_manager.save_trips([t.to_dict() for t in self.saved_trips])
        self.activity_history.append(f"Confirmed and saved trip {plan.trip_id} ({plan.destination_name})")
        return plan

    def get_optimization_options(self, plan: TripPlan) -> Dict[str, Any]:
        dest = self.get_destination(plan.destination_name)
        return TripOptimizer.analyze_over_budget(plan, dest, self.destinations)

    def generate_itinerary(self, plan: TripPlan, dest: Optional[Destination] = None) -> List[Dict[str, Any]]:
        if dest is None:
            dest = self.get_destination(plan.destination_name)

        highlights = dest.highlights or [f"{dest.name} Scenic Viewpoint", f"{dest.name} Local Bazaar"]
        itinerary: List[Dict[str, Any]] = []

        if plan.days == 1 and plan.nights == 0:
            itinerary.append(
                {
                    "day": 1,
                    "title": f"Same-Day Excursion: {plan.departure_city} to {dest.name} & Return",
                    "activities": [
                        f"Early morning departure from {plan.departure_city} via {plan.transport_pref}.",
                        f"Guided sightseeing at {highlights[0]} and {highlights[min(1, len(highlights)-1)]}.",
                        "Local cuisine lunch and evening tea break.",
                        f"Same-day return journey to {plan.departure_city} (0 overnight stay).",
                    ],
                    "overnight": "None (Same-day return)",
                }
            )
            return itinerary

        for day_num in range(1, plan.days + 1):
            has_night = day_num <= plan.nights
            overnight_text = (
                f"Overnight stay at {plan.accommodation_pref} in {dest.name}"
                if has_night
                else f"Return journey to {plan.departure_city} (No overnight stay)"
            )

            if day_num == 1:
                activities = [
                    f"Depart from {plan.departure_city} for {dest.name} ({dest.region}) via {plan.transport_pref}.",
                    f"Arrival, check-in/refreshment, and afternoon visit to {highlights[0]}.",
                    "Evening dinner and local market stroll.",
                ]
                title = f"Departure & Arrival in {dest.name}"
            elif day_num == plan.days:
                activities = [
                    "Breakfast and final morning sightseeing / souvenir shopping.",
                    f"Departure from {dest.name} back to {plan.departure_city} via {plan.transport_pref}.",
                    f"Arrival at {plan.departure_city} and trip conclusion.",
                ]
                title = f"Departure from {dest.name} & Return to {plan.departure_city}"
            else:
                spot = highlights[(day_num - 1) % len(highlights)]
                activities = [
                    f"Breakfast followed by full-day exploration of {spot}.",
                    f"{plan.travel_category}-tier outdoor activities and photography.",
                    "Dinner and leisure evening.",
                ]
                title = f"Exploring {spot}"

            itinerary.append(
                {
                    "day": day_num,
                    "title": title,
                    "activities": activities,
                    "overnight": overnight_text,
                }
            )
        return itinerary