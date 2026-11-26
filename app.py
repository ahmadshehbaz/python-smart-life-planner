from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file
from utils.data_manager import DataManager
from services.trip_planner import TripPlanner
from services.budget_manager import MonthlyBudgetManager
from services.report_generator import ReportGenerator
from pdf.pdf_generator import PDFReportGenerator
from utils.validators import ValidationError

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__, template_folder=str(BASE_DIR / "templates"))
dm = DataManager(BASE_DIR)
trip_planner = TripPlanner(dm)
budget_manager = MonthlyBudgetManager(dm)
pdf_generator = PDFReportGenerator(dm)


@app.route("/")
def index():
    destinations = [d.name for d in trip_planner.destinations]
    dev_info = dm.load_developer_info()
    return render_template("index.html", destinations=destinations, dev_info=dev_info)


@app.route("/api/plan-trip", methods=["POST"])
def api_plan_trip():
    data = request.json or {}
    try:
        plan = trip_planner.create_trip_plan(
            available_budget=data.get("budget"),
            travellers=data.get("travellers"),
            destination_name=data.get("destination"),
            departure_city=data.get("departure"),
            days=data.get("days"),
            nights=data.get("nights"),
            travel_category=data.get("category", "Standard"),
            transport_pref=data.get("transport", "Shared Van"),
            accommodation_pref=data.get("accommodation", "Standard Hotel"),
            destination_type=data.get("dest_type", "Any"),
        )
        response = {"status": "ok", "plan": plan.to_dict()}
        if plan.feasibility_status == "Over Budget":
            opt = trip_planner.get_optimization_options(plan)
            response["optimization"] = {
                "increase_budget": opt["increase_budget"],
                "alternatives": [a.to_dict() for a in opt["alternatives"]],
            }
        return jsonify(response)
    except (ValidationError, ValueError) as exc:
        return jsonify({"status": "error", "message": str(exc)}), 400


@app.route("/api/trip-pdf", methods=["POST"])
def api_trip_pdf():
    data = request.json or {}
    try:
        plan = trip_planner.create_trip_plan(
            available_budget=data.get("available_budget"),
            travellers=data.get("travellers"),
            destination_name=data.get("destination_name"),
            departure_city=data.get("departure_city"),
            days=data.get("days"),
            nights=data.get("nights"),
            travel_category=data.get("travel_category", "Standard"),
            transport_pref=data.get("transport_pref", "Shared Van"),
            accommodation_pref=data.get("accommodation_pref", "Standard Hotel"),
            destination_type=data.get("destination_type", "Any"),
        )
        confirmed = trip_planner.confirm_trip_plan(plan)
        report_data = ReportGenerator.build_trip_report_data(confirmed, trip_planner.cost_disclaimer)
        pdf_path = pdf_generator.generate_trip_pdf(report_data)
        return send_file(
            pdf_path.resolve(),
            as_attachment=True,
            download_name=pdf_path.name,
            mimetype="application/pdf",
        )
    except Exception as exc:
        return jsonify({"status": "error", "message": str(exc)}), 400


@app.route("/api/budget-summary", methods=["POST"])
def api_budget_summary():
    data = request.json or {}
    try:
        budget = budget_manager.create_budget(
            month=data.get("month", "Current Month"),
            budget_type=data.get("budget_type", "Home & Kitchen"),
            total_available=data.get("total_available"),
        )
        for cat, amt in (data.get("planned") or {}).items():
            if cat in budget.planned_categories:
                budget_manager.update_category_plan(budget, cat, amt)
            else:
                budget_manager.add_category(budget, cat, amt)

        for exp in (data.get("expenses") or []):
            budget_manager.record_expense(
                budget,
                category_name=exp["category"],
                amount=exp["amount"],
                description=exp.get("description", ""),
            )

        summary = budget_manager.calculate_summary(budget)
        if data.get("generate_pdf"):
            budget_manager.confirm_budget(budget)
            report_data = ReportGenerator.build_budget_report_data(budget, budget_manager)
            pdf_path = pdf_generator.generate_budget_pdf(report_data)
            return send_file(
                pdf_path.resolve(),
                as_attachment=True,
                download_name=pdf_path.name,
                mimetype="application/pdf",
            )

        return jsonify({"status": "ok", "summary": summary})
    except (ValidationError, ValueError) as exc:
        return jsonify({"status": "error", "message": str(exc)}), 400


if __name__ == "__main__":
    app.run(debug=True, port=5000)