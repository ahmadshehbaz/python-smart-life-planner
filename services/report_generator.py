from datetime import datetime
from typing import Dict, Any
from models.trip import TripPlan
from models.budget import Budget
from services.budget_manager import MonthlyBudgetManager
from utils.calculations import format_pkr


class ReportGenerator:
    """Formats structured summaries for terminal rendering and PDF payload generation."""

    @staticmethod
    def build_trip_report_data(plan: TripPlan, disclaimer: str = "") -> Dict[str, Any]:
        if not plan.confirmed:
            raise ValueError("Trip plan must be confirmed before generating a final report.")
        if not plan.breakdown:
            raise ValueError("Trip cost breakdown is missing.")

        report_id = f"RPT-TRIP-{datetime.now().strftime('%Y%m%d%H%M%S%f')[:18]}"
        return {
            "report_id": report_id,
            "report_type": "Pakistan Trip Plan",
            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "trip_id": plan.trip_id,
            "destination": plan.destination_name,
            "departure_city": plan.departure_city,
            "destination_type": plan.destination_type,
            "travellers": plan.travellers,
            "days": plan.days,
            "nights": plan.nights,
            "travel_category": plan.travel_category,
            "transport_pref": plan.transport_pref,
            "accommodation_pref": plan.accommodation_pref,
            "available_budget": plan.available_budget,
            "breakdown": dict(plan.breakdown),
            "feasibility_status": plan.feasibility_status,
            "budget_difference": plan.budget_difference,
            "itinerary": list(plan.itinerary),
            "disclaimer": disclaimer
            or "All costs are estimated averages in PKR and not guaranteed market prices.",
        }

    @staticmethod
    def format_trip_terminal_summary(plan: TripPlan) -> str:
        bd = plan.breakdown or {}
        diff_label = (
            f"Remaining Balance: {format_pkr(plan.budget_difference)}"
            if plan.budget_difference >= 0
            else f"Budget Shortage:   {format_pkr(abs(plan.budget_difference))}"
        )
        lines = [
            "=" * 64,
            f"  PAKISTAN TRIP PLAN SUMMARY ({plan.trip_id})",
            "=" * 64,
            f"  Route:           {plan.departure_city} -> {plan.destination_name} ({plan.destination_type})",
            f"  Duration:        {plan.days} Day(s), {plan.nights} Night(s) | Travellers: {plan.travellers}",
            f"  Preferences:     {plan.travel_category} | {plan.transport_pref} | {plan.accommodation_pref}",
            "-" * 64,
            f"  Transportation:  {format_pkr(bd.get('transportation', 0))}",
            f"  Accommodation:   {format_pkr(bd.get('accommodation', 0))} ({bd.get('required_rooms', 0)} room(s))",
            f"  Food:            {format_pkr(bd.get('food', 0))}",
            f"  Activities:      {format_pkr(bd.get('activities', 0))}",
            f"  Miscellaneous:   {format_pkr(bd.get('miscellaneous', 0))}",
            f"  Emergency (10%): {format_pkr(bd.get('emergency_allowance', 0))}",
            "-" * 64,
            f"  TOTAL ESTIMATED: {format_pkr(bd.get('total_cost', 0))} ({format_pkr(bd.get('cost_per_person', 0))} / person)",
            f"  AVAILABLE BUDGET:{format_pkr(plan.available_budget)}",
            f"  {diff_label}",
            f"  STATUS:          {plan.feasibility_status.upper()}",
            "=" * 64,
        ]
        return "\n".join(lines)

    @staticmethod
    def build_budget_report_data(budget: Budget, manager: MonthlyBudgetManager) -> Dict[str, Any]:
        if not budget.confirmed:
            raise ValueError("Monthly budget must be confirmed before generating a final report.")
        summary = manager.calculate_summary(budget)
        report_id = f"RPT-BUD-{datetime.now().strftime('%Y%m%d%H%M%S%f')[:18]}"
        return {
            "report_id": report_id,
            "report_type": "Monthly Financial Report",
            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            **summary,
        }

    @staticmethod
    def format_budget_terminal_summary(budget: Budget, manager: MonthlyBudgetManager) -> str:
        s = manager.calculate_summary(budget)
        lines = [
            "=" * 72,
            f"  MONTHLY FINANCIAL SUMMARY - {s['month']} ({s['budget_type']})",
            "=" * 72,
            f"  Available Budget:  {format_pkr(s['total_available'])}",
            f"  Total Planned:     {format_pkr(s['total_planned'])} (Unallocated: {format_pkr(s['unallocated_amount'])})",
            f"  Total Actual:      {format_pkr(s['total_actual'])}",
            f"  Remaining Balance: {format_pkr(s['remaining_balance'])}",
            f"  Net Savings:       {format_pkr(s['savings'])} ({s['savings_percentage']:.2f}%)",
            "-" * 72,
            f"  {'Category':<26} {'Planned':>13} {'Actual':>13} {'Diff':>13}",
            "-" * 72,
        ]
        for row in s["category_breakdown"]:
            flag = " !" if row["overspent"] else ""
            lines.append(
                f"  {row['category']:<26} {row['planned']:>13,.2f} {row['actual']:>13,.2f} {row['difference']:>13,.2f}{flag}"
            )
        lines.append("=" * 72)
        return "\n".join(lines)