from collections import Counter, defaultdict, deque
from datetime import datetime
from typing import Dict, List, Optional, Any
from models.budget import Budget
from models.expense import Expense
from utils.calculations import round_currency
from utils.data_manager import DataManager
from utils.validators import Validators, ValidationError


class MonthlyBudgetManager:
    """Manages monthly household and personal budgets, categories, expenses, and analytics."""

    HOME_AND_KITCHEN_CATEGORIES = [
        "Grocery",
        "Electricity",
        "Gas",
        "Water",
        "Internet",
        "Rent",
        "Kitchen Supplies",
        "Medical Expenses",
        "Transportation",
        "Emergency Savings",
        "Other Expenses",
    ]

    PERSONAL_FINANCE_CATEGORIES = [
        "Cosmetics & Personal Care",
        "Fitness & Gym",
        "Health & Medical",
        "Shopping",
        "Clothing",
        "Food & Restaurants",
        "Transportation",
        "Education",
        "Entertainment",
        "Investments & Savings",
        "Other Expenses",
    ]

    BUDGET_TYPES = ("Home & Kitchen", "Personal Finance")

    def __init__(self, data_manager: DataManager) -> None:
        self.data_manager = data_manager
        self.budgets: List[Budget] = [
            Budget.from_dict(item) for item in self.data_manager.load_budgets()
        ]
        self.activity_history: deque[str] = deque(maxlen=25)

    def create_budget(
        self,
        month: str,
        budget_type: str,
        total_available: object,
        initialize_defaults: bool = True,
    ) -> Budget:
        clean_month = Validators.validate_non_empty_text(month, "Budget month", max_len=30)
        clean_type = Validators.validate_choice(budget_type, self.BUDGET_TYPES, "Budget type")
        amount = Validators.validate_positive_float(total_available, "Total monthly available amount")

        default_cats = (
            self.HOME_AND_KITCHEN_CATEGORIES
            if clean_type == "Home & Kitchen"
            else self.PERSONAL_FINANCE_CATEGORIES
        )
        planned = {cat: 0.0 for cat in default_cats} if initialize_defaults else {}

        budget_id = f"BUD-{datetime.now().strftime('%Y%m%d%H%M%S%f')[:18]}"
        budget = Budget(
            budget_id=budget_id,
            month=clean_month,
            budget_type=clean_type,
            total_available=amount,
            planned_categories=planned,
        )
        self.budgets.append(budget)
        self.save_all()
        self.activity_history.append(f"Created {clean_type} budget for {clean_month}")
        return budget

    def add_category(self, budget: Budget, category_name: str, planned_amount: object = 0.0) -> None:
        clean_name = Validators.validate_non_empty_text(category_name, "Category name", max_len=40)
        amount = Validators.validate_non_negative_float(planned_amount, "Planned category amount")
        existing_lower = {k.lower() for k in budget.planned_categories}
        if clean_name.lower() in existing_lower:
            raise ValidationError(f"Category '{clean_name}' already exists in this budget.")
        budget.planned_categories[clean_name] = amount
        self.save_all()
        self.activity_history.append(f"Added category '{clean_name}' (PKR {amount:,.2f})")

    def update_category_plan(self, budget: Budget, category_name: str, planned_amount: object) -> None:
        matched = self._resolve_category_name(budget, category_name)
        amount = Validators.validate_non_negative_float(planned_amount, "Planned category amount")
        budget.planned_categories[matched] = amount
        self.save_all()
        self.activity_history.append(f"Updated planned amount for '{matched}' to PKR {amount:,.2f}")

    def remove_category(self, budget: Budget, category_name: str) -> None:
        matched = self._resolve_category_name(budget, category_name)
        del budget.planned_categories[matched]
        self.save_all()
        self.activity_history.append(f"Removed category '{matched}'")

    def record_expense(
        self,
        budget: Budget,
        category_name: str,
        amount: object,
        description: str = "",
        date_str: Optional[str] = None,
        expense_id: Optional[str] = None,
    ) -> Expense:
        matched_cat = self._resolve_category_name(budget, category_name)
        valid_amount = Validators.validate_positive_float(amount, "Expense amount")
        valid_date = Validators.validate_date(date_str)
        clean_desc = (description or f"{matched_cat} expense").strip()

        if expense_id:
            clean_id = Validators.validate_non_empty_text(expense_id, "Expense ID", max_len=30)
            if any(e.expense_id == clean_id for e in budget.expenses):
                raise ValidationError(f"Duplicate expense ID '{clean_id}'.")
        else:
            clean_id = f"EXP-{len(budget.expenses) + 1:03d}-{datetime.now().strftime('%H%M%S%f')[:8]}"

        expense = Expense(
            expense_id=clean_id,
            category=matched_cat,
            amount=valid_amount,
            description=clean_desc,
            date=valid_date,
        )
        budget.expenses.append(expense)
        self.save_all()
        self.activity_history.append(f"Recorded expense {clean_id}: PKR {valid_amount:,.2f} under {matched_cat}")
        return expense

    def update_expense(
        self,
        budget: Budget,
        expense_id: str,
        amount: Optional[object] = None,
        description: Optional[str] = None,
        category_name: Optional[str] = None,
        date_str: Optional[str] = None,
    ) -> Expense:
        target = next((e for e in budget.expenses if e.expense_id == expense_id), None)
        if not target:
            raise ValidationError(f"Expense ID '{expense_id}' not found.")

        if amount is not None:
            target.amount = Validators.validate_positive_float(amount, "Expense amount")
        if description is not None and description.strip():
            target.description = description.strip()
        if category_name is not None:
            target.category = self._resolve_category_name(budget, category_name)
        if date_str is not None:
            target.date = Validators.validate_date(date_str)

        self.save_all()
        self.activity_history.append(f"Updated expense {expense_id}")
        return target

    def delete_expense(self, budget: Budget, expense_id: str) -> Expense:
        for idx, exp in enumerate(budget.expenses):
            if exp.expense_id == expense_id:
                removed = budget.expenses.pop(idx)
                self.save_all()
                self.activity_history.append(f"Deleted expense {expense_id}")
                return removed
        raise ValidationError(f"Expense ID '{expense_id}' does not exist.")

    def group_expenses_by_category(self, budget: Budget) -> Dict[str, List[Expense]]:
        """Uses collections.defaultdict to group expense objects by category."""
        grouped: defaultdict[str, List[Expense]] = defaultdict(list)
        for exp in budget.expenses:
            grouped[exp.category].append(exp)
        return dict(grouped)

    def get_category_totals(self, budget: Budget) -> Counter:
        """Uses collections.Counter to sum actual spending per category."""
        totals: Counter = Counter()
        for exp in budget.expenses:
            totals[exp.category] = round_currency(totals[exp.category] + exp.amount)
        return totals

    def calculate_summary(self, budget: Budget) -> Dict[str, Any]:
        total_planned = round_currency(sum(budget.planned_categories.values()))
        actual_by_cat = self.get_category_totals(budget)
        total_actual = round_currency(sum(actual_by_cat.values()))

        remaining_balance = round_currency(budget.total_available - total_actual)
        unallocated_amount = round_currency(budget.total_available - total_planned)

        # Savings equals positive remaining balance; 0 if overspent
        savings = max(0.0, remaining_balance)
        savings_percentage = round((savings / budget.total_available) * 100.0, 2) if budget.total_available > 0 else 0.0

        all_cats = list(budget.planned_categories.keys())
        for cat in actual_by_cat:
            if cat not in budget.planned_categories:
                all_cats.append(cat)

        category_breakdown: List[Dict[str, Any]] = []
        overspending_categories: List[Dict[str, Any]] = []

        for cat in all_cats:
            planned_amt = round_currency(budget.planned_categories.get(cat, 0.0))
            actual_amt = round_currency(actual_by_cat.get(cat, 0.0))
            diff = round_currency(planned_amt - actual_amt)
            is_over = actual_amt > planned_amt
            row = {
                "category": cat,
                "planned": planned_amt,
                "actual": actual_amt,
                "difference": diff,
                "overspent": is_over,
            }
            category_breakdown.append(row)
            if is_over:
                overspending_categories.append(
                    {
                        "category": cat,
                        "planned": planned_amt,
                        "actual": actual_amt,
                        "overspent_by": round_currency(actual_amt - planned_amt),
                    }
                )

        return {
            "budget_id": budget.budget_id,
            "month": budget.month,
            "budget_type": budget.budget_type,
            "total_available": budget.total_available,
            "total_planned": total_planned,
            "total_actual": total_actual,
            "remaining_balance": remaining_balance,
            "unallocated_amount": unallocated_amount,
            "planned_exceeds_available": total_planned > budget.total_available,
            "overall_overspent": total_actual > budget.total_available,
            "overall_overspent_by": round_currency(max(0.0, total_actual - budget.total_available)),
            "savings": savings,
            "savings_percentage": savings_percentage,
            "category_breakdown": category_breakdown,
            "overspending_categories": overspending_categories,
        }

    def confirm_budget(self, budget: Budget) -> Budget:
        budget.confirmed = True
        self.save_all()
        self.activity_history.append(f"Confirmed monthly budget {budget.budget_id} ({budget.month})")
        return budget

    def save_all(self) -> None:
        self.data_manager.save_budgets([b.to_dict() for b in self.budgets])

    def _resolve_category_name(self, budget: Budget, category_name: str) -> str:
        if not category_name or not category_name.strip():
            raise ValidationError("Category name cannot be empty.")
        cleaned = category_name.strip().lower()
        for existing in budget.planned_categories:
            if existing.lower() == cleaned:
                return existing
        raise ValidationError(f"Category '{category_name}' does not exist in this budget.")