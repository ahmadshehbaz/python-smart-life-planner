from dataclasses import dataclass
from utils.calculations import round_currency


@dataclass
class FeasibilityResult:
    status: str  # "Within Budget", "Exactly Within Budget", or "Over Budget"
    is_affordable: bool
    available_budget: float
    total_cost: float
    difference: float  # positive = remaining balance, negative = shortage amount
    explanation: str


class TripFeasibilityChecker:
    WITHIN = "Within Budget"
    EXACT = "Exactly Within Budget"
    OVER = "Over Budget"

    @classmethod
    def check(
        cls,
        available_budget: float,
        total_cost: float,
        subtotal: float = 0.0,
        emergency_allowance: float = 0.0,
    ) -> FeasibilityResult:
        budget = round_currency(available_budget)
        cost = round_currency(total_cost)
        diff = round_currency(budget - cost)

        if abs(diff) < 0.005:
            return FeasibilityResult(
                status=cls.EXACT,
                is_affordable=True,
                available_budget=budget,
                total_cost=cost,
                difference=0.0,
                explanation="Estimated trip cost matches your available budget to the exact rupee.",
            )

        if diff > 0:
            return FeasibilityResult(
                status=cls.WITHIN,
                is_affordable=True,
                available_budget=budget,
                total_cost=cost,
                difference=diff,
                explanation=f"Trip is affordable with PKR {diff:,.2f} remaining buffer.",
            )

        shortage = abs(diff)
        emergency_note = ""
        if subtotal > 0 and subtotal <= budget < cost:
            emergency_note = (
                f" Note: Base trip subtotal (PKR {subtotal:,.2f}) fits your budget, "
                f"but the mandatory emergency allowance (PKR {emergency_allowance:,.2f}) pushes it over."
            )

        return FeasibilityResult(
            status=cls.OVER,
            is_affordable=False,
            available_budget=budget,
            total_cost=cost,
            difference=-shortage,
            explanation=f"Trip exceeds your budget by PKR {shortage:,.2f}.{emergency_note}",
        )