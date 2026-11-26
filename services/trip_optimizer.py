from dataclasses import dataclass
from typing import List, Optional, Dict, Any
from models.destination import Destination
from models.trip import TripPlan
from services.trip_calculator import TripCostCalculator
from services.feasibility_checker import TripFeasibilityChecker
from utils.calculations import round_currency


@dataclass
class TripAlternative:
    strategy: str
    description: str
    destination_name: str
    travellers: int
    days: int
    nights: int
    travel_category: str
    transport_pref: str
    accommodation_pref: str
    total_cost: float
    remaining_budget: float
    score: float

    def to_dict(self) -> Dict[str, Any]:
        return {
            "strategy": self.strategy,
            "description": self.description,
            "destination_name": self.destination_name,
            "travellers": self.travellers,
            "days": self.days,
            "nights": self.nights,
            "travel_category": self.travel_category,
            "transport_pref": self.transport_pref,
            "accommodation_pref": self.accommodation_pref,
            "total_cost": self.total_cost,
            "remaining_budget": self.remaining_budget,
            "score": self.score,
        }


class TripOptimizer:
    """Dynamically calculates and ranks strictly affordable alternatives when a trip exceeds budget."""

    @classmethod
    def analyze_over_budget(
        cls,
        plan: TripPlan,
        current_dest: Destination,
        all_destinations: List[Destination],
    ) -> Dict[str, Any]:
        current_cost = TripCostCalculator.calculate(
            destination=current_dest,
            travellers=plan.travellers,
            days=plan.days,
            nights=plan.nights,
            travel_category=plan.travel_category,
            transport_pref=plan.transport_pref,
            accommodation_pref=plan.accommodation_pref,
            emergency_pct=plan.emergency_pct,
        )

        shortage = round_currency(current_cost.total_cost - plan.available_budget)
        increase_budget_option = {
            "minimum_required_budget": current_cost.total_cost,
            "additional_budget_needed": max(0.0, shortage),
        }

        alternatives: List[TripAlternative] = []

        # 1. Reduce Travellers (keep destination, duration, preferences)
        max_feasible_travellers = cls._find_max_travellers(plan, current_dest)
        if max_feasible_travellers is not None and max_feasible_travellers < plan.travellers:
            bd = TripCostCalculator.calculate(
                current_dest,
                max_feasible_travellers,
                plan.days,
                plan.nights,
                plan.travel_category,
                plan.transport_pref,
                plan.accommodation_pref,
                plan.emergency_pct,
            )
            alternatives.append(
                cls._build_alternative(
                    strategy="Reduce Travellers",
                    description=f"Reduce group size from {plan.travellers} to {max_feasible_travellers} traveller(s) at {current_dest.name}.",
                    plan=plan,
                    dest=current_dest,
                    travellers=max_feasible_travellers,
                    days=plan.days,
                    nights=plan.nights,
                    category=plan.travel_category,
                    transport=plan.transport_pref,
                    accommodation=plan.accommodation_pref,
                    total_cost=bd.total_cost,
                )
            )

        # 2. Reduce Duration (keep destination and travellers)
        feasible_duration = cls._find_max_duration(plan, current_dest)
        if feasible_duration is not None:
            f_days, f_nights = feasible_duration
            if (f_days, f_nights) != (plan.days, plan.nights):
                bd = TripCostCalculator.calculate(
                    current_dest,
                    plan.travellers,
                    f_days,
                    f_nights,
                    plan.travel_category,
                    plan.transport_pref,
                    plan.accommodation_pref,
                    plan.emergency_pct,
                )
                alternatives.append(
                    cls._build_alternative(
                        strategy="Reduce Duration",
                        description=f"Shorten {current_dest.name} trip to {f_days} day(s), {f_nights} night(s).",
                        plan=plan,
                        dest=current_dest,
                        travellers=plan.travellers,
                        days=f_days,
                        nights=f_nights,
                        category=plan.travel_category,
                        transport=plan.transport_pref,
                        accommodation=plan.accommodation_pref,
                        total_cost=bd.total_cost,
                    )
                )

        # 3. Adjust Preferences (downgrade category, transport, accommodation)
        pref_option = cls._find_cheaper_preferences(plan, current_dest)
        if pref_option is not None:
            cat, trans, acc, bd = pref_option
            alternatives.append(
                cls._build_alternative(
                    strategy="Adjust Preferences",
                    description=f"Switch {current_dest.name} to {cat} tier ({trans}, {acc}).",
                    plan=plan,
                    dest=current_dest,
                    travellers=plan.travellers,
                    days=plan.days,
                    nights=plan.nights,
                    category=cat,
                    transport=trans,
                    accommodation=acc,
                    total_cost=bd.total_cost,
                )
            )

        # 4. Change Destination (retain travellers, duration, preferences where supported)
        for dest in all_destinations:
            if dest.name.lower() == current_dest.name.lower():
                continue
            if plan.destination_type != "Any" and dest.category != plan.destination_type:
                continue

            cat = plan.travel_category if plan.travel_category in dest.supported_categories else dest.supported_categories[0]
            trans = plan.transport_pref if plan.transport_pref in dest.supported_transport else dest.supported_transport[0]
            acc = plan.accommodation_pref if plan.accommodation_pref in dest.supported_accommodation else dest.supported_accommodation[0]

            bd = TripCostCalculator.calculate(
                dest,
                plan.travellers,
                plan.days,
                plan.nights,
                cat,
                trans,
                acc,
                plan.emergency_pct,
            )
            if TripFeasibilityChecker.check(plan.available_budget, bd.total_cost).is_affordable:
                alternatives.append(
                    cls._build_alternative(
                        strategy="Change Destination",
                        description=f"Switch destination to {dest.name} ({dest.category}) for {plan.days}D/{plan.nights}N.",
                        plan=plan,
                        dest=dest,
                        travellers=plan.travellers,
                        days=plan.days,
                        nights=plan.nights,
                        category=cat,
                        transport=trans,
                        accommodation=acc,
                        total_cost=bd.total_cost,
                    )
                )

        # Strict verification: filter out any alternative exceeding available_budget
        verified = [
            alt for alt in alternatives if round_currency(alt.total_cost) <= round_currency(plan.available_budget)
        ]
        verified.sort(key=lambda a: a.score, reverse=True)

        return {
            "increase_budget": increase_budget_option,
            "alternatives": verified,
            "any_affordable_found": len(verified) > 0,
        }

    @classmethod
    def _find_max_travellers(cls, plan: TripPlan, dest: Destination) -> Optional[int]:
        for count in range(plan.travellers - 1, 0, -1):
            bd = TripCostCalculator.calculate(
                dest,
                count,
                plan.days,
                plan.nights,
                plan.travel_category,
                plan.transport_pref,
                plan.accommodation_pref,
                plan.emergency_pct,
            )
            if TripFeasibilityChecker.check(plan.available_budget, bd.total_cost).is_affordable:
                return count
        return None

    @classmethod
    def _find_max_duration(cls, plan: TripPlan, dest: Destination) -> Optional[tuple[int, int]]:
        for d in range(plan.days, 0, -1):
            max_n = min(plan.nights, d)
            for n in range(max_n, -1, -1):
                if (d, n) == (plan.days, plan.nights):
                    continue
                bd = TripCostCalculator.calculate(
                    dest,
                    plan.travellers,
                    d,
                    n,
                    plan.travel_category,
                    plan.transport_pref,
                    plan.accommodation_pref,
                    plan.emergency_pct,
                )
                if TripFeasibilityChecker.check(plan.available_budget, bd.total_cost).is_affordable:
                    return (d, n)
        return None

    @classmethod
    def _find_cheaper_preferences(cls, plan: TripPlan, dest: Destination):
        categories = [c for c in ("Budget", "Standard", "Premium") if c in dest.supported_categories]
        transports = sorted(
            dest.supported_transport,
            key=lambda t: TripCostCalculator.TRANSPORT_MULTIPLIERS.get(t, 1.0),
        )
        accommodations = sorted(
            dest.supported_accommodation,
            key=lambda a: TripCostCalculator.ACCOMMODATION_MULTIPLIERS.get(a, 1.0),
        )

        best_candidate = None
        best_cost = float("inf")

        for cat in categories:
            for trans in transports:
                for acc in accommodations:
                    if (cat, trans, acc) == (plan.travel_category, plan.transport_pref, plan.accommodation_pref):
                        continue
                    bd = TripCostCalculator.calculate(
                        dest,
                        plan.travellers,
                        plan.days,
                        plan.nights,
                        cat,
                        trans,
                        acc,
                        plan.emergency_pct,
                    )
                    if TripFeasibilityChecker.check(plan.available_budget, bd.total_cost).is_affordable:
                        # Prefer the richest affordable option closest to budget without exceeding
                        if bd.total_cost < best_cost:
                            best_cost = bd.total_cost
                            best_candidate = (cat, trans, acc, bd)
        return best_candidate

    @classmethod
    def _build_alternative(
        cls,
        strategy: str,
        description: str,
        plan: TripPlan,
        dest: Destination,
        travellers: int,
        days: int,
        nights: int,
        category: str,
        transport: str,
        accommodation: str,
        total_cost: float,
    ) -> TripAlternative:
        remaining = round_currency(plan.available_budget - total_cost)
        dest_match = 25.0 if dest.name.lower() == plan.destination_name.lower() else (
            15.0 if (plan.destination_type == "Any" or dest.category == plan.destination_type) else 5.0
        )
        traveller_ratio = (travellers / plan.travellers) * 30.0
        days_ratio = (days / plan.days) * 25.0
        affordability_ratio = max(0.0, (remaining / plan.available_budget) * 20.0)
        score = round(dest_match + traveller_ratio + days_ratio + affordability_ratio, 2)

        return TripAlternative(
            strategy=strategy,
            description=description,
            destination_name=dest.name,
            travellers=travellers,
            days=days,
            nights=nights,
            travel_category=category,
            transport_pref=transport,
            accommodation_pref=accommodation,
            total_cost=total_cost,
            remaining_budget=remaining,
            score=score,
        )