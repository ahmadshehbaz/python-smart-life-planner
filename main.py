from pathlib import Path
from typing import Optional
from models.budget import Budget
from models.trip import TripPlan
from pdf.pdf_generator import PDFReportGenerator
from services.budget_manager import MonthlyBudgetManager
from services.report_generator import ReportGenerator
from services.trip_planner import TripPlanner
from utils.calculations import format_pkr
from utils.data_manager import DataManager
from utils.validators import ValidationError


class SmartLifePlanner:
    """Menu-driven CLI orchestrating Pakistan Trip Planner and Monthly Budget Manager."""

    def __init__(self, base_dir: str | Path = ".") -> None:
        self.data_manager = DataManager(base_dir)
        self.trip_planner = TripPlanner(self.data_manager)
        self.budget_manager = MonthlyBudgetManager(self.data_manager)
        self.pdf_generator = PDFReportGenerator(self.data_manager)

    def run(self) -> None:
        while True:
            print("\n" + "=" * 54)
            print("        SMART LIFE PLANNER - MAIN MENU")
            print("=" * 54)
            print("1. Pakistan Trip Planner")
            print("2. Monthly Budget Manager")
            print("3. View Previous Reports")
            print("4. Developer Information")
            print("5. Exit")
            choice = input("Select an option (1-5): ").strip()

            if choice == "1":
                self._trip_planner_menu()
            elif choice == "2":
                self._budget_manager_menu()
            elif choice == "3":
                self._view_previous_reports()
            elif choice == "4":
                self._show_developer_info()
            elif choice == "5":
                print("Thank you for using Smart Life Planner. Goodbye!")
                break
            else:
                print("[Error] Invalid menu option. Please enter a number from 1 to 5.")

    # ---------------- MODULE 1: PAKISTAN TRIP PLANNER ----------------
    def _trip_planner_menu(self) -> None:
        active_plan: Optional[TripPlan] = None
        while True:
            print("\n--- PAKISTAN TRIP PLANNER ---")
            print("1. Plan a New Trip")
            print("2. Modify Current Draft/Plan")
            print("3. View Day-Wise Itinerary")
            print("4. Confirm Plan & Generate PDF Report")
            print("5. View Saved Confirmed Trips")
            print("6. Back to Main Menu")
            choice = input("Select an option (1-6): ").strip()

            try:
                if choice == "1":
                    active_plan = self._handle_new_trip()
                elif choice == "2":
                    if not active_plan:
                        print("[Info] No active trip in session. Plan a new trip first.")
                    else:
                        active_plan = self._handle_modify_trip(active_plan)
                elif choice == "3":
                    if not active_plan:
                        print("[Info] No active trip in session.")
                    else:
                        self._display_itinerary(active_plan)
                elif choice == "4":
                    if not active_plan:
                        print("[Info] No active trip to confirm.")
                    else:
                        self._handle_confirm_trip(active_plan)
                elif choice == "5":
                    self._list_saved_trips()
                elif choice == "6":
                    break
                else:
                    print("[Error] Invalid option. Choose 1-6.")
            except (ValidationError, ValueError) as exc:
                print(f"[Validation Error] {exc}")

    def _handle_new_trip(self) -> TripPlan:
        print(f"\nNote: {self.trip_planner.cost_disclaimer}")
        dest_type = input("Preferred Destination Type (Mountains / Historical Places / Lakes & Nature / Any) [Any]: ").strip() or "Any"
        matching = self.trip_planner.list_destinations(dest_type)
        print("Available Destinations:", ", ".join(d.name for d in matching))

        destination = input("Destination Name: ").strip()
        departure = input("Departure City: ").strip()
        budget = input("Available Budget (PKR): ").strip()
        travellers = input("Number of Travellers: ").strip()
        days = input("Number of Days: ").strip()
        nights = input("Number of Nights (0 for day trip): ").strip()
        category = input("Travel Category (Budget / Standard / Premium) [Standard]: ").strip() or "Standard"
        transport = input("Transport Preference (Bus / Train / Shared Van / Private Car / 4x4 Jeep / Air + Jeep) [Shared Van]: ").strip() or "Shared Van"
        accommodation = input("Accommodation Preference (Guest House / Standard Hotel / Resort) [Standard Hotel]: ").strip() or "Standard Hotel"

        plan = self.trip_planner.create_trip_plan(
            available_budget=budget,
            travellers=travellers,
            destination_name=destination,
            departure_city=departure,
            days=days,
            nights=nights,
            travel_category=category,
            transport_pref=transport,
            accommodation_pref=accommodation,
            destination_type=dest_type,
        )
        print("\n" + ReportGenerator.format_trip_terminal_summary(plan))

        if plan.feasibility_status == "Over Budget":
            self._display_optimization_suggestions(plan)
        return plan

    def _display_optimization_suggestions(self, plan: TripPlan) -> None:
        analysis = self.trip_planner.get_optimization_options(plan)
        inc = analysis["increase_budget"]
        print("\n--- INTELLIGENT OPTIMIZATION & ALTERNATIVES ---")
        print(
            f"Option A (Increase Budget): Minimum required budget is {format_pkr(inc['minimum_required_budget'])} "
            f"(Add {format_pkr(inc['additional_budget_needed'])})."
        )
        alts = analysis["alternatives"]
        if not alts:
            print("No destination, traveller, duration, or preference combination fits within your current budget.")
            return
        print("\nRanked Affordable Alternatives (100% within your budget):")
        for idx, alt in enumerate(alts, start=1):
            print(
                f"  {idx}. [{alt.strategy}] {alt.description} | "
                f"Cost: {format_pkr(alt.total_cost)} | Remaining: {format_pkr(alt.remaining_budget)}"
            )

    def _handle_modify_trip(self, current_plan: TripPlan) -> TripPlan:
        print("\nLeave any field blank to keep current value:")
        updates = {}
        b = input(f"Available Budget [{current_plan.available_budget}]: ").strip()
        if b:
            updates["available_budget"] = b
        t = input(f"Travellers [{current_plan.travellers}]: ").strip()
        if t:
            updates["travellers"] = t
        d = input(f"Days [{current_plan.days}]: ").strip()
        if d:
            updates["days"] = d
        n = input(f"Nights [{current_plan.nights}]: ").strip()
        if n:
            updates["nights"] = n
        dest = input(f"Destination [{current_plan.destination_name}]: ").strip()
        if dest:
            updates["destination_name"] = dest
        cat = input(f"Travel Category [{current_plan.travel_category}]: ").strip()
        if cat:
            updates["travel_category"] = cat
        tr = input(f"Transport [{current_plan.transport_pref}]: ").strip()
        if tr:
            updates["transport_pref"] = tr
        acc = input(f"Accommodation [{current_plan.accommodation_pref}]: ").strip()
        if acc:
            updates["accommodation_pref"] = acc

        if not updates:
            print("[Info] No changes entered.")
            return current_plan

        draft, _ = self.trip_planner.modify_trip_plan(current_plan, updates)
        print("\n--- PREVIEW OF UPDATED TRIP ---")
        print(ReportGenerator.format_trip_terminal_summary(draft))
        if draft.feasibility_status == "Over Budget":
            self._display_optimization_suggestions(draft)

        confirm = input("Apply these changes to your active plan? (y/n): ").strip().lower()
        if confirm == "y":
            print("[Success] Changes applied.")
            return draft
        print("[Cancelled] Changes discarded; previous plan preserved.")
        return current_plan

    def _display_itinerary(self, plan: TripPlan) -> None:
        print(f"\n--- DAY-WISE ITINERARY: {plan.destination_name.upper()} ---")
        for day in plan.itinerary:
            print(f"\nDay {day['day']}: {day['title']}")
            for act in day["activities"]:
                print(f"  - {act}")
            print(f"  Stay: {day['overnight']}")

    def _handle_confirm_trip(self, plan: TripPlan) -> None:
        print("\n" + ReportGenerator.format_trip_terminal_summary(plan))
        ans = input("Confirm this final trip plan and generate PDF report? (y/n): ").strip().lower()
        if ans != "y":
            print("[Cancelled] Trip plan not confirmed. PDF was not generated.")
            return
        confirmed = self.trip_planner.confirm_trip_plan(plan)
        report_data = ReportGenerator.build_trip_report_data(confirmed, self.trip_planner.cost_disclaimer)
        pdf_path = self.pdf_generator.generate_trip_pdf(report_data)
        print(f"[Success] Trip confirmed and saved! PDF generated at: {pdf_path}")

    def _list_saved_trips(self) -> None:
        if not self.trip_planner.saved_trips:
            print("[Info] No confirmed trips saved yet.")
            return
        for t in self.trip_planner.saved_trips:
            total = (t.breakdown or {}).get("total_cost", 0.0)
            print(
                f"- {t.trip_id}: {t.departure_city} -> {t.destination_name} "
                f"({t.days}D/{t.nights}N, {t.travellers} pax) | Total: {format_pkr(total)} | {t.feasibility_status}"
            )

    # ---------------- MODULE 2: MONTHLY BUDGET MANAGER ----------------
    def _budget_manager_menu(self) -> None:
        active_budget: Optional[Budget] = (
            self.budget_manager.budgets[-1] if self.budget_manager.budgets else None
        )
        while True:
            label = f"{active_budget.month} ({active_budget.budget_type})" if active_budget else "None"
            print(f"\n--- MONTHLY BUDGET MANAGER [Active: {label}] ---")
            print("1. Create New Monthly Budget")
            print("2. Select Existing Monthly Budget")
            print("3. Manage Categories (Add / Set Planned / Remove)")
            print("4. Manage Expenses (Record / Update / Delete / View)")
            print("5. View Financial Summary & Overspending Alerts")
            print("6. Confirm Budget & Generate PDF Report")
            print("7. Back to Main Menu")
            choice = input("Select an option (1-7): ").strip()

            try:
                if choice == "1":
                    month = input("Budget Month (e.g., November 2026): ").strip()
                    btype = input("Budget Type (Home & Kitchen / Personal Finance): ").strip()
                    amount = input("Total Available Monthly Amount (PKR): ").strip()
                    active_budget = self.budget_manager.create_budget(month, btype, amount)
                    print(f"[Success] Created {active_budget.budget_type} budget for {active_budget.month}.")
                elif choice == "2":
                    active_budget = self._select_budget()
                elif choice == "3":
                    if not active_budget:
                        print("[Info] Create or select a budget first.")
                    else:
                        self._manage_categories_submenu(active_budget)
                elif choice == "4":
                    if not active_budget:
                        print("[Info] Create or select a budget first.")
                    else:
                        self._manage_expenses_submenu(active_budget)
                elif choice == "5":
                    if not active_budget:
                        print("[Info] Create or select a budget first.")
                    else:
                        print("\n" + ReportGenerator.format_budget_terminal_summary(active_budget, self.budget_manager))
                elif choice == "6":
                    if not active_budget:
                        print("[Info] Create or select a budget first.")
                    else:
                        self._handle_confirm_budget(active_budget)
                elif choice == "7":
                    break
                else:
                    print("[Error] Invalid option. Choose 1-7.")
            except (ValidationError, ValueError) as exc:
                print(f"[Validation Error] {exc}")

    def _select_budget(self) -> Optional[Budget]:
        if not self.budget_manager.budgets:
            print("[Info] No saved budgets found.")
            return None
        for idx, b in enumerate(self.budget_manager.budgets, start=1):
            print(f"  {idx}. {b.month} - {b.budget_type} (Available: {format_pkr(b.total_available)})")
        raw = input("Enter number to select: ").strip()
        if not raw.isdigit() or not (1 <= int(raw) <= len(self.budget_manager.budgets)):
            print("[Error] Invalid selection.")
            return None
        return self.budget_manager.budgets[int(raw) - 1]

    def _manage_categories_submenu(self, budget: Budget) -> None:
        print("\nCurrent Categories & Planned Amounts:")
        for cat, amt in budget.planned_categories.items():
            print(f"  - {cat}: {format_pkr(amt)}")
        print("\n1. Add Custom Category\n2. Set/Update Planned Amount\n3. Remove Category")
        op = input("Choice (1-3): ").strip()
        if op == "1":
            name = input("New Category Name: ").strip()
            amt = input("Planned Amount (PKR) [0]: ").strip() or "0"
            self.budget_manager.add_category(budget, name, amt)
            print("[Success] Category added.")
        elif op == "2":
            name = input("Category Name: ").strip()
            amt = input("Planned Amount (PKR): ").strip()
            self.budget_manager.update_category_plan(budget, name, amt)
            print("[Success] Planned amount updated.")
        elif op == "3":
            name = input("Category Name to Remove: ").strip()
            self.budget_manager.remove_category(budget, name)
            print("[Success] Category removed.")

    def _manage_expenses_submenu(self, budget: Budget) -> None:
        print("\n1. Record Expense\n2. Update Expense\n3. Delete Expense\n4. View All Expenses")
        op = input("Choice (1-4): ").strip()
        if op == "1":
            print("Categories:", ", ".join(budget.planned_categories.keys()))
            cat = input("Category: ").strip()
            amt = input("Amount (PKR): ").strip()
            desc = input("Description: ").strip()
            dt = input("Date (YYYY-MM-DD) [Today]: ").strip() or None
            exp = self.budget_manager.record_expense(budget, cat, amt, desc, dt)
            print(f"[Success] Recorded expense ID {exp.expense_id}.")
        elif op == "2":
            eid = input("Expense ID to update: ").strip()
            amt = input("New Amount (leave blank to keep): ").strip() or None
            desc = input("New Description (leave blank to keep): ").strip() or None
            self.budget_manager.update_expense(budget, eid, amount=amt, description=desc)
            print("[Success] Expense updated.")
        elif op == "3":
            eid = input("Expense ID to delete: ").strip()
            self.budget_manager.delete_expense(budget, eid)
            print("[Success] Expense deleted.")
        elif op == "4":
            if not budget.expenses:
                print("[Info] No expenses recorded yet.")
                return
            for e in budget.expenses:
                print(f"  [{e.expense_id}] {e.date} | {e.category} | {format_pkr(e.amount)} | {e.description}")

    def _handle_confirm_budget(self, budget: Budget) -> None:
        print("\n" + ReportGenerator.format_budget_terminal_summary(budget, self.budget_manager))
        ans = input("Confirm this monthly budget and generate PDF report? (y/n): ").strip().lower()
        if ans != "y":
            print("[Cancelled] Budget not confirmed. PDF was not generated.")
            return
        self.budget_manager.confirm_budget(budget)
        report_data = ReportGenerator.build_budget_report_data(budget, self.budget_manager)
        pdf_path = self.pdf_generator.generate_budget_pdf(report_data)
        print(f"[Success] Budget confirmed! PDF generated at: {pdf_path}")

    # ---------------- PREVIOUS REPORTS & DEVELOPER INFO ----------------
    def _view_previous_reports(self) -> None:
        records = self.data_manager.load_report_records()
        print("\n--- PREVIOUSLY GENERATED REPORTS ---")
        if not records:
            print("[Info] No PDF reports have been generated yet.")
            return
        for r in records:
            print(f"- [{r['report_id']}] {r['type']}: {r['title']} ({r['generated_at']}) -> {r['file_path']}")

    def _show_developer_info(self) -> None:
        dev = self.data_manager.load_developer_info()
        print("\n--- DEVELOPER INFORMATION ---")
        print(f"  Name:            {dev['developer_name']}")
        print(f"  GitHub Username: {dev['github_username']}")
        print(f"  Email:           {dev['email']}")


if __name__ == "__main__":
    SmartLifePlanner().run()