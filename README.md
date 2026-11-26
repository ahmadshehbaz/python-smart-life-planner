# Smart Life Planner – Pakistan Trip Planner & Monthly Budget Manager

## 1. Project Overview & Problem Statement
Planning domestic travel in Pakistan and managing monthly personal or household cash flows often fail when costs are estimated loosely without accounting for group room capacity, emergency buffers, or category-level overspending. **Smart Life Planner** solves both problems in one unified Python CLI application featuring dynamic cost optimization, JSON persistence, automated `reportlab` PDF reporting, and a `pytest` verification suite.

## 2. Features & Workflows
### Module 1: Pakistan Trip Planner
- Evaluates trips across 9 Pakistani destinations (**Murree, Nathiagali, Swat, Kalam, Hunza, Skardu, Naran, Lahore, Islamabad**).
- Separates **Days** and **Nights** (supporting 0-night same-day excursions with zero accommodation cost).
- Classifies plans as **Within Budget**, **Exactly Within Budget**, or **Over Budget**.
- **Intelligent Optimization Engine**: When over budget, dynamically computes exact minimum budget needed and ranks strictly affordable alternatives across:
  1. Reducing travellers
  2. Reducing days/nights
  3. Downgrading travel/transport/accommodation tiers
  4. Switching destinations matching user preferences
- Supports safe draft modifications with explicit confirmation or cancellation before saving or generating PDFs.

### Module 2: Monthly Budget Manager
- Supports **Home & Kitchen** and **Personal Finance** templates plus custom categories.
- Tracks planned vs. actual spending, remaining balance, net savings, savings percentage, and category/overall overspending alerts.

## 3. Python Concepts, OOP & Collections Used
- **OOP Architecture**: Separation of models (`Destination`, `TripPlan`, `Expense`, `Budget`), domain services (`TripCostCalculator`, `TripFeasibilityChecker`, `TripOptimizer`, `TripPlanner`, `MonthlyBudgetManager`, `ReportGenerator`), persistence (`DataManager`), and rendering (`PDFReportGenerator`).
- **`collections` Module**:
  - `collections.namedtuple` (`CostBreakdown`): Immutable structured financial breakdown for trip calculations.
  - `collections.Counter`: Aggregates actual monthly spending per category.
  - `collections.defaultdict`: Groups `Expense` records by category cleanly.
  - `collections.deque`: Maintains bounded recent activity history across planner and budget sessions.

## 4. Destination Cost Assumptions
All figures in `data/destinations.json` are estimated planning averages in **PKR** (not guaranteed market rates). Base costs scale by travel tier (`Budget: 0.85x`, `Standard: 1.0x`, `Premium: 1.35x`), transport mode, accommodation tier, room capacity (`ceil(travellers / capacity)`), and a **10% emergency contingency allowance**.

## 5. Setup, Execution & Testing
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure developer details in config/developer.json
# 3. Run the application
python main.py

# 4. Run automated Pytest suite
pytest -v