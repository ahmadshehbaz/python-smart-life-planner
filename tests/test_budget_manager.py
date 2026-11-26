import pytest
from utils.validators import ValidationError


def test_budget_crud_and_overspending_calculations(temp_env):
    mgr = temp_env["budget_mgr"]
    budget = mgr.create_budget("November 2026", "Home & Kitchen", 100000)
    mgr.update_category_plan(budget, "Grocery", 25000)
    mgr.update_category_plan(budget, "Rent", 40000)
    mgr.add_category(budget, "Solar Maintenance", 5000)

    e1 = mgr.record_expense(budget, "Grocery", 28000, "Monthly ration", "2026-11-05")
    e2 = mgr.record_expense(budget, "Rent", 40000, "House rent", "2026-11-01")

    summary = mgr.calculate_summary(budget)
    assert summary["total_planned"] == 70000.0
    assert summary["total_actual"] == 68000.0
    assert summary["remaining_balance"] == 32000.0
    assert summary["savings"] == 32000.0
    assert summary["savings_percentage"] == 32.0
    assert len(summary["overspending_categories"]) == 1
    assert summary["overspending_categories"][0]["category"] == "Grocery"
    assert summary["overspending_categories"][0]["overspent_by"] == 3000.0

    # Update & delete expense
    mgr.update_expense(budget, e1.expense_id, amount=20000)
    assert mgr.calculate_summary(budget)["overspending_categories"] == []
    mgr.delete_expense(budget, e2.expense_id)
    assert mgr.calculate_summary(budget)["total_actual"] == 20000.0


def test_budget_edge_cases_duplicates_and_missing_ids(temp_env):
    mgr = temp_env["budget_mgr"]
    budget = mgr.create_budget("December 2026", "Personal Finance", 50000)

    with pytest.raises(ValidationError):
        mgr.add_category(budget, "fitness & gym", 3000)  # duplicate case-insensitive

    mgr.record_expense(budget, "Education", 5000, "Books", expense_id="EXP-CUSTOM-1")
    with pytest.raises(ValidationError):
        mgr.record_expense(budget, "Education", 2000, "Notes", expense_id="EXP-CUSTOM-1")

    with pytest.raises(ValidationError):
        mgr.delete_expense(budget, "NON-EXISTENT-ID")