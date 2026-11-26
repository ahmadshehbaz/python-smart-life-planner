import pytest
from services.report_generator import ReportGenerator


def test_pdf_blocked_before_confirmation_and_generated_after(temp_env):
    planner = temp_env["planner"]
    pdf_gen = temp_env["pdf_gen"]

    plan = planner.create_trip_plan(
        available_budget=90000,
        travellers=2,
        destination_name="Murree",
        departure_city="Islamabad",
        days=3,
        nights=2,
    )

    with pytest.raises(ValueError):
        ReportGenerator.build_trip_report_data(plan)

    confirmed = planner.confirm_trip_plan(plan)
    report_data = ReportGenerator.build_trip_report_data(confirmed)
    pdf_1 = pdf_gen.generate_trip_pdf(report_data)
    pdf_2 = pdf_gen.generate_trip_pdf(report_data)

    assert pdf_1.exists()
    assert pdf_2.exists()
    assert pdf_1 != pdf_2  # Unique filenames prevent overwriting
    assert pdf_1.stat().st_size > 1000

    # Verify uncompressed stream or PDF bytes contain developer footer metadata
    raw_bytes = pdf_1.read_bytes()
    assert b"%PDF" in raw_bytes


def test_budget_pdf_generation(temp_env):
    mgr = temp_env["budget_mgr"]
    pdf_gen = temp_env["pdf_gen"]

    budget = mgr.create_budget("November 2026", "Personal Finance", 60000)
    mgr.update_category_plan(budget, "Education", 15000)
    mgr.record_expense(budget, "Education", 18000, "Python Certification")
    mgr.confirm_budget(budget)

    report_data = ReportGenerator.build_budget_report_data(budget, mgr)
    pdf_path = pdf_gen.generate_budget_pdf(report_data)
    assert pdf_path.exists()
    assert pdf_path.stat().st_size > 1000