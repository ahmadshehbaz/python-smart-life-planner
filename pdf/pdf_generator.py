from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)
from utils.calculations import format_pkr
from utils.data_manager import DataManager


class PDFReportGenerator:
    """Generates multi-page ReportLab PDF reports with developer footers and page numbers."""

    PRIMARY_COLOR = colors.HexColor("#1B4332")
    ACCENT_COLOR = colors.HexColor("#2D6A4F")
    LIGHT_BG = colors.HexColor("#F1F8F5")
    ALERT_BG = colors.HexColor("#FDECEC")

    def __init__(self, data_manager: DataManager) -> None:
        self.data_manager = data_manager
        self.reports_dir = Path(self.data_manager.reports_dir)
        self.reports_dir.mkdir(parents=True, exist_ok=True)

    def _unique_filepath(self, prefix: str, report_id: str) -> Path:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        candidate = self.reports_dir / f"{prefix}_{report_id}_{timestamp}.pdf"
        counter = 1
        while candidate.exists():
            candidate = self.reports_dir / f"{prefix}_{report_id}_{timestamp}_{counter}.pdf"
            counter += 1
        return candidate

    def _draw_footer(self, canvas, doc, dev_info: Dict[str, str]) -> None:
        canvas.saveState()
        width, _ = A4
        canvas.setStrokeColor(colors.lightgrey)
        canvas.line(18 * mm, 16 * mm, width - 18 * mm, 16 * mm)

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#444444"))
        footer_left = (
            f"Developer: {dev_info['developer_name']} | "
            f"GitHub: @{dev_info['github_username']} | "
            f"Email: {dev_info['email']}"
        )
        canvas.drawString(18 * mm, 11 * mm, footer_left)
        canvas.drawRightString(width - 18 * mm, 11 * mm, f"Page {doc.page}")
        canvas.restoreState()

    def _build_styles(self):
        styles = getSampleStyleSheet()
        styles.add(
            ParagraphStyle(
                name="AppHeader",
                fontName="Helvetica-Bold",
                fontSize=18,
                textColor=self.PRIMARY_COLOR,
                spaceAfter=4,
            )
        )
        styles.add(
            ParagraphStyle(
                name="ReportSubtitle",
                fontName="Helvetica-Bold",
                fontSize=13,
                textColor=self.ACCENT_COLOR,
                spaceAfter=10,
            )
        )
        styles.add(
            ParagraphStyle(
                name="SectionTitle",
                fontName="Helvetica-Bold",
                fontSize=11,
                textColor=self.PRIMARY_COLOR,
                spaceBefore=10,
                spaceAfter=6,
            )
        )
        styles.add(
            ParagraphStyle(
                name="SmallNote",
                fontName="Helvetica-Oblique",
                fontSize=8.5,
                textColor=colors.HexColor("#555555"),
                spaceBefore=6,
            )
        )
        return styles

    def generate_trip_pdf(self, report_data: Dict[str, Any]) -> Path:
        if not report_data or "breakdown" not in report_data or "report_id" not in report_data:
            raise ValueError("Invalid trip report data provided for PDF generation.")

        dev_info = self.data_manager.load_developer_info()
        pdf_path = self._unique_filepath("trip_plan", report_data["report_id"])
        styles = self._build_styles()

        doc = SimpleDocTemplate(
            str(pdf_path),
            pagesize=A4,
            leftMargin=18 * mm,
            rightMargin=18 * mm,
            topMargin=18 * mm,
            bottomMargin=22 * mm,
        )

        story: List[Any] = [
            Paragraph("Smart Life Planner", styles["AppHeader"]),
            Paragraph("Pakistan Trip Plan", styles["ReportSubtitle"]),
            Paragraph(
                f"<b>Report ID:</b> {report_data['report_id']} &nbsp;&nbsp;|&nbsp;&nbsp; "
                f"<b>Generated Date:</b> {report_data['generated_at']}",
                styles["Normal"],
            ),
            Spacer(1, 8),
            Paragraph("1. Trip Overview & Preferences", styles["SectionTitle"]),
        ]

        overview_rows = [
            ["Departure City", report_data["departure_city"], "Destination", report_data["destination"]],
            ["Destination Type", report_data["destination_type"], "Travellers", str(report_data["travellers"])],
            ["Duration", f"{report_data['days']} Day(s), {report_data['nights']} Night(s)", "Travel Category", report_data["travel_category"]],
            ["Transport", report_data["transport_pref"], "Accommodation", report_data["accommodation_pref"]],
        ]
        overview_table = Table(overview_rows, colWidths=[38 * mm, 48 * mm, 38 * mm, 50 * mm])
        overview_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), self.LIGHT_BG),
                    ("BACKGROUND", (2, 0), (2, -1), self.LIGHT_BG),
                    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                    ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 9),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("PADDING", (0, 0), (-1, -1), 5),
                ]
            )
        )
        story.append(overview_table)

        bd = report_data["breakdown"]
        diff = float(report_data["budget_difference"])
        diff_label = "Remaining Balance" if diff >= 0 else "Budget Shortage"

        story.append(Paragraph("2. Financial Breakdown (PKR)", styles["SectionTitle"]))
        cost_rows = [
            ["Expense Component", "Details", "Amount (PKR)"],
            ["Transportation", f"{report_data['travellers']} traveller(s) via {report_data['transport_pref']}", format_pkr(bd["transportation"])],
            ["Accommodation", f"{bd['required_rooms']} room(s) x {report_data['nights']} night(s)", format_pkr(bd["accommodation"])],
            ["Food & Dining", f"{report_data['travellers']} traveller(s) x {report_data['days']} day(s)", format_pkr(bd["food"])],
            ["Activities", "Sightseeing & local activities", format_pkr(bd["activities"])],
            ["Miscellaneous", "Local tolls, permits & sundries", format_pkr(bd["miscellaneous"])],
            ["Emergency Allowance", "Contingency reserve (10%)", format_pkr(bd["emergency_allowance"])],
            ["Total Estimated Cost", f"Cost per person: {format_pkr(bd['cost_per_person'])}", format_pkr(bd["total_cost"])],
            ["Available Budget", f"Feasibility: {report_data['feasibility_status']}", format_pkr(report_data["available_budget"])],
            [diff_label, "Final budget variance", format_pkr(abs(diff))],
        ]
        cost_table = Table(cost_rows, colWidths=[52 * mm, 76 * mm, 46 * mm])
        cost_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), self.PRIMARY_COLOR),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTNAME", (0, 7), (-1, 9), "Helvetica-Bold"),
                    ("BACKGROUND", (0, 7), (-1, 7), self.LIGHT_BG),
                    ("ALIGN", (2, 0), (2, -1), "RIGHT"),
                    ("FONTSIZE", (0, 0), (-1, -1), 9),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("PADDING", (0, 0), (-1, -1), 5),
                ]
            )
        )
        story.append(cost_table)

        story.append(Paragraph("3. Day-Wise Itinerary", styles["SectionTitle"]))
        for idx, day_item in enumerate(report_data.get("itinerary", [])):
            if idx > 0 and idx % 5 == 0:
                story.append(PageBreak())
            story.append(Paragraph(f"<b>Day {day_item['day']}: {day_item['title']}</b>", styles["Normal"]))
            for act in day_item.get("activities", []):
                story.append(Paragraph(f"&bull; {act}", styles["Normal"]))
            story.append(Paragraph(f"<i>Stay: {day_item.get('overnight', '')}</i>", styles["SmallNote"]))
            story.append(Spacer(1, 5))

        story.append(Paragraph(f"Disclaimer: {report_data.get('disclaimer', '')}", styles["SmallNote"]))

        doc.build(
            story,
            onFirstPage=lambda c, d: self._draw_footer(c, d, dev_info),
            onLaterPages=lambda c, d: self._draw_footer(c, d, dev_info),
        )

        self.data_manager.append_report_record(
            {
                "report_id": report_data["report_id"],
                "type": "Trip Plan",
                "title": f"{report_data['destination']} ({report_data['days']}D/{report_data['nights']}N)",
                "file_path": str(pdf_path),
                "generated_at": report_data["generated_at"],
            }
        )
        return pdf_path

    def generate_budget_pdf(self, report_data: Dict[str, Any]) -> Path:
        if not report_data or "category_breakdown" not in report_data or "report_id" not in report_data:
            raise ValueError("Invalid monthly budget report data provided for PDF generation.")

        dev_info = self.data_manager.load_developer_info()
        pdf_path = self._unique_filepath("monthly_budget", report_data["report_id"])
        styles = self._build_styles()

        doc = SimpleDocTemplate(
            str(pdf_path),
            pagesize=A4,
            leftMargin=18 * mm,
            rightMargin=18 * mm,
            topMargin=18 * mm,
            bottomMargin=22 * mm,
        )

        story: List[Any] = [
            Paragraph("Smart Life Planner", styles["AppHeader"]),
            Paragraph("Monthly Financial Report", styles["ReportSubtitle"]),
            Paragraph(
                f"<b>Report ID:</b> {report_data['report_id']} &nbsp;&nbsp;|&nbsp;&nbsp; "
                f"<b>Budget Month:</b> {report_data['month']} &nbsp;&nbsp;|&nbsp;&nbsp; "
                f"<b>Report Date:</b> {report_data['generated_at']}",
                styles["Normal"],
            ),
            Spacer(1, 8),
            Paragraph("1. Executive Financial Summary", styles["SectionTitle"]),
        ]

        summary_rows = [
            ["Budget Type", report_data["budget_type"], "Total Available", format_pkr(report_data["total_available"])],
            ["Total Planned", format_pkr(report_data["total_planned"]), "Unallocated Amount", format_pkr(report_data["unallocated_amount"])],
            ["Total Actual Spent", format_pkr(report_data["total_actual"]), "Remaining Balance", format_pkr(report_data["remaining_balance"])],
            ["Net Savings", format_pkr(report_data["savings"]), "Savings Percentage", f"{report_data['savings_percentage']:.2f}%"],
        ]
        summary_table = Table(summary_rows, colWidths=[40 * mm, 47 * mm, 42 * mm, 45 * mm])
        summary_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), self.LIGHT_BG),
                    ("BACKGROUND", (2, 0), (2, -1), self.LIGHT_BG),
                    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                    ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 9),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("PADDING", (0, 0), (-1, -1), 5),
                ]
            )
        )
        story.append(summary_table)

        story.append(Paragraph("2. Category-Wise Financial Breakdown", styles["SectionTitle"]))
        cat_rows = [["Category", "Planned (PKR)", "Actual (PKR)", "Difference (PKR)", "Status"]]
        table_style_cmds = [
            ("BACKGROUND", (0, 0), (-1, 0), self.PRIMARY_COLOR),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ALIGN", (1, 1), (3, -1), "RIGHT"),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 5),
        ]

        for idx, row in enumerate(report_data["category_breakdown"], start=1):
            status_text = "OVERSPENT" if row["overspent"] else "Within Plan"
            cat_rows.append(
                [
                    row["category"],
                    f"{row['planned']:,.2f}",
                    f"{row['actual']:,.2f}",
                    f"{row['difference']:,.2f}",
                    status_text,
                ]
            )
            if row["overspent"]:
                table_style_cmds.append(("BACKGROUND", (0, idx), (-1, idx), self.ALERT_BG))

        cat_table = Table(cat_rows, colWidths=[52 * mm, 32 * mm, 32 * mm, 34 * mm, 24 * mm], repeatRows=1)
        cat_table.setStyle(TableStyle(table_style_cmds))
        story.append(cat_table)

        overspent_list = report_data.get("overspending_categories", [])
        story.append(Paragraph("3. Overspending & Risk Alerts", styles["SectionTitle"]))
        if not overspent_list and not report_data.get("overall_overspent"):
            story.append(Paragraph("No categories exceeded their planned allocations.", styles["Normal"]))
        else:
            if report_data.get("overall_overspent"):
                story.append(
                    Paragraph(
                        f"<b>Overall Budget Exceeded:</b> Total spending exceeded available funds by "
                        f"{format_pkr(report_data['overall_overspent_by'])}.",
                        styles["Normal"],
                    )
                )
            for item in overspent_list:
                story.append(
                    Paragraph(
                        f"&bull; <b>{item['category']}</b>: Planned {format_pkr(item['planned'])}, "
                        f"Spent {format_pkr(item['actual'])} (Over by {format_pkr(item['overspent_by'])}).",
                        styles["Normal"],
                    )
                )

        doc.build(
            story,
            onFirstPage=lambda c, d: self._draw_footer(c, d, dev_info),
            onLaterPages=lambda c, d: self._draw_footer(c, d, dev_info),
        )

        self.data_manager.append_report_record(
            {
                "report_id": report_data["report_id"],
                "type": "Monthly Budget",
                "title": f"{report_data['month']} ({report_data['budget_type']})",
                "file_path": str(pdf_path),
                "generated_at": report_data["generated_at"],
            }
        )
        return pdf_path