<a id="top"></a>
<div align="center">

<img src="docs/assets/banner.svg" alt="Smart Life Planner banner" width="100%"/>

# 🧭 Smart Life Planner
### Pakistan Trip Planner & Monthly Budget Manager (Web + CLI)

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20App-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![ReportLab](https://img.shields.io/badge/PDF-ReportLab-D9383A?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](https://www.reportlab.com/)
[![Pytest](https://img.shields.io/badge/Tests-Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![Storage](https://img.shields.io/badge/Storage-LocalStorage%20%26%20JSON-2D6A4F?style=for-the-badge&logo=json&logoColor=white)](#storage)

**A full-stack Python & Flask planning suite with dynamic travel cost optimization, household & personal finance tracking, browser `localStorage` persistence, and automated multi-page PDF reports.**

[🌐 Live Preview](#live-preview) · [📂 Repository](https://github.com/ahmadshehbaz/python-smart-life-planner) · [🧪 Test Results](#tests) · [📸 Screenshots](#screenshots)

</div>

---

## 📋 Table of Contents

1. [Problem Statement & Overview](#overview)
2. [Topic Key Points](#key-points)
3. [Core Concepts & Technical Points](#concepts)
4. [Live Preview](#live-preview)
5. [Core Features](#features)
6. [System Architecture](#architecture)
7. [UML Diagrams](#uml)
8. [Trip Optimization Engine](#optimizer)
9. [OOP Design & Python Collections](#oop)
10. [Web Dashboard & Storage Architecture](#storage)
11. [Project Folder Structure](#structure)
12. [Installation & Execution](#install)
13. [Test Cases & Results](#tests)
14. [Output & Screenshots](#screenshots)
15. [Technologies Used](#tech)
16. [Limitations & Future Improvements](#future)
17. [Author](#author)

---

<a id="overview"></a>
## 🎯 Problem Statement & Overview

Planning domestic tours across Pakistan and managing monthly expenses often fails because of hidden cost multipliers: hotel room capacity limits, missing emergency reserves, and untracked category overspending.

**Smart Life Planner** addresses both problems with two modules that share one Object-Oriented Python code base:

<div align="center">
<img src="docs/assets/modules.svg" alt="Module overview" width="90%"/>
</div>

| Module | What it does |
| :-- | :-- |
| 🏔️ **Pakistan Trip Planner** | Calculates travel budgets across **9 destinations**, checks feasibility to the exact rupee, builds day-wise itineraries, and ranks alternatives when a plan is over budget. |
| 💰 **Monthly Budget Manager** | Tracks **Home & Kitchen** and **Personal Finance** budgets, detects category-level and overall overspending, computes savings ratio, and exports PDF statements. |

---

<a id="key-points"></a>
## 🔑 Topic Key Points

- 🧱 **Object-Oriented design:** separate `models`, `services`, `utils`, and `pdf` packages with single-responsibility classes.
- 🗺️ **9 curated destinations:** Murree, Nathiagali, Swat, Kalam, Hunza, Skardu, Naran, Lahore, Islamabad.
- 🌙 **Independent days & nights:** supports 0-night day trips (`PKR 0.00` accommodation) with the rule `0 <= nights <= days`.
- 🏨 **Ceiling room allocation:** `rooms = ⌈travellers ÷ room_capacity⌉`.
- 🛡️ **10% emergency contingency** added to every trip estimate.
- 🎯 **Feasibility classifier:** `Within Budget` / `Exact Budget` / `Over Budget`.
- 🧠 **Smart optimizer:** recomputes real costs and keeps only alternatives that fit the budget.
- 🧪 **Draft-safe editing:** modifications happen on a cloned draft; cancelling leaves the confirmed plan untouched.
- 💾 **Dual persistence:** browser `localStorage` + atomic, corruption-safe server JSON.
- 📄 **PDF reports:** multi-page ReportLab output with developer footers.
- 🧰 **Python collections:** `namedtuple`, `Counter`, `defaultdict`, `deque`.
- ✅ **Automated tests:** Pytest suite with isolated `tmp_path` fixtures.

---

<a id="concepts"></a>
## 🧩 Core Concepts & Key Technical Points

| Concept | Implementation | Purpose | Benefit |
| :-- | :-- | :-- | :-- |
| Object-Oriented Programming | Separate model and service classes (`models/`, `services/`) | Give each class one responsibility | Easier testing and maintenance |
| `namedtuple` | `CostBreakdown` in `models/trip.py` | Hold the cost components of a trip | Immutable and readable fields |
| `Counter` | `services/budget_manager.py` | Total actual spending per category | Short, fast aggregation |
| `defaultdict` | `services/budget_manager.py` | Group expenses by category | No manual key checks |
| `deque` | Planner and budget manager audit logs (`maxlen=25`) | Keep the most recent actions | Bounded memory use |
| Flask REST API | `app.py` | Connect the UI to the Python engine | Clean frontend/backend split |
| JSON persistence | `data/*.json` via `utils/data_manager.py` | Store records on the server | Human-readable storage |
| Browser LocalStorage | `slp_trips`, `slp_budget` | Keep data across page reloads | Works without a database |
| Input validation | `utils/validators.py` | Reject bad values early | Prevents invalid state |
| Atomic file operations | `utils/data_manager.py` | Safe writes and corrupted-file recovery | Protects stored data |
| Budget feasibility | `FeasibilityChecker` | Classify a trip against the budget | Exact-rupee decisions |
| Optimization algorithms | `TripOptimizer` | Recompute costs for alternatives | Only affordable options shown |
| PDF generation | `pdf/pdf_generator.py` (ReportLab) | Export trip and budget reports | Shareable, printable output |
| Unit testing | `tests/` with Pytest | Verify each module independently | Regression safety |

> 🔎 **Verify before submitting:** file and class names above are taken from the project description; confirm each against your source files.

---

<a id="live-preview"></a>
## 🌐 Live Preview

| Environment | Link | Notes |
| :-- | :-- | :-- |
| 🖥️ Local server | **http://127.0.0.1:5000** | Works only on your own computer after running `python app.py` |
| 📂 GitHub repository | [ahmadshehbaz/python-smart-life-planner](https://github.com/ahmadshehbaz/python-smart-life-planner) | Source code |
| ☁️ Hosted demo | [python-smart-life-planner](https://python-smart-life-planner.vercel.app/) | Confirm this link opens before submitting; remove this row if it does not |

**Demo GIF** (record with ScreenToGif or Peek and save as `docs/demo.gif`):

![Live demo](docs/demo.gif)

---

<a id="features"></a>
## ✨ Core Features

### 🏔️ Module 1: Pakistan Trip Planner
- Multi-variable cost engine (transport, accommodation, food, activities, contingency).
- Three service tiers: **Budget / Standard / Premium**.
- Transport options: Bus, Shared Van, Private Car, 4x4 Jeep.
- Accommodation options: Guest House, Standard Hotel, Resort.
- Dynamic day-wise itinerary (arrival, sightseeing, highlights, return).
- Exact-rupee feasibility check and ranked smart alternatives.
- Confirmed-trip PDF download.

### 💰 Module 2: Monthly Budget Manager
- **Home & Kitchen template:** Grocery, Electricity, Gas, Water, Internet, Rent, Kitchen Supplies, Medical Expenses, Transportation, Emergency Savings, Other.
- **Personal Finance template:** Cosmetics & Personal Care, Fitness & Gym, Health & Medical, Shopping, Clothing, Food & Restaurants, Transportation, Education, Entertainment, Investments & Savings, Other.
- Custom categories, full expense CRUD with unique IDs and date validation.
- Category overspending flags, unallocated funds, net savings percentage.
- Budget statement PDF export.

---

<a id="architecture"></a>
## 🏗️ System Architecture

<div align="center">
<img src="docs/assets/architecture.svg" alt="Layered architecture diagram" width="90%"/>
</div>

```mermaid
flowchart TD
    UI["Web UI (index.html)"] <--> LS[("Browser LocalStorage")]
    UI -->|HTTP JSON| API["Flask App / REST API"]
    CLI["CLI (main.py)"] --> SVC
    API --> SVC["Services Layer"]
    SVC --> MOD["Models Layer"]
    SVC --> UTL["Utilities: validators, data_manager"]
    SVC --> PDF["PDF Generator (ReportLab)"]
    UTL --> JSON[("data/*.json")]
    PDF --> REP[("reports/")]
```

---

<a id="uml"></a>
## 📐 UML Diagrams

> GitHub renders the Mermaid blocks below automatically.

### 1️⃣ Use Case Diagram

```mermaid
flowchart LR
    U(["👤 User"])
    subgraph TP["Trip Planner"]
        T1("Enter trip details")
        T2("Calculate cost and feasibility")
        T3("View smart alternatives")
        T4("Modify draft plan")
        T5("Confirm and save trip")
        T6("Download trip PDF")
    end
    subgraph BM["Budget Manager"]
        B1("Select budget template")
        B2("Add / update / delete expense")
        B3("View overspending and savings")
        B4("Download budget PDF")
        B5("Reset data")
    end
    U --> T1 & T2 & T3 & T4 & T5 & T6
    U --> B1 & B2 & B3 & B4 & B5
    T2 -. includes .-> T3
    T5 -. extends .-> T6
```

### 2️⃣ Class Diagram

```mermaid
classDiagram
    class Destination {
        +str name
        +str type
        +int room_capacity
        +dict costs
        +validate()
    }
    class CostBreakdown {
        <<namedtuple>>
        +transport
        +accommodation
        +food
        +activities
        +contingency
        +total_cost
        +cost_per_person
        +required_rooms
    }
    class TripPlan {
        +str departure_city
        +Destination destination
        +int travellers
        +int days
        +int nights
        +float budget
        +CostBreakdown breakdown
        +str feasibility_status
        +bool confirmed
        +clone()
    }
    class Expense {
        +int id
        +str category
        +float amount
        +str description
        +date date
    }
    class Budget {
        +str month
        +str budget_type
        +float total_available
        +dict planned
        +list~Expense~ expenses
    }
    class TripCalculator {
        +calculate(plan)
    }
    class FeasibilityChecker {
        +check(plan)
    }
    class TripOptimizer {
        +suggest(plan)
    }
    class TripPlanner {
        -deque audit_log
        +create_plan()
        +modify_draft()
        +confirm()
        +build_itinerary()
    }
    class BudgetManager {
        -Counter totals
        -defaultdict grouped
        -deque audit_log
        +add_expense()
        +update_expense()
        +delete_expense()
        +summary()
    }
    class PDFGenerator {
        +trip_pdf(plan)
        +budget_pdf(summary)
    }
    class DataManager {
        +load_json()
        +save_json_atomic()
    }

    TripPlan "1" --> "1" Destination
    TripPlan "1" --> "1" CostBreakdown
    Budget "1" o-- "*" Expense
    TripPlanner ..> TripCalculator
    TripPlanner ..> FeasibilityChecker
    TripPlanner ..> TripOptimizer
    TripOptimizer ..> TripCalculator
    TripPlanner ..> PDFGenerator
    BudgetManager ..> PDFGenerator
    TripPlanner ..> DataManager
    BudgetManager ..> DataManager
```

> 🔎 Class and method names should be checked against your source files; adjust the diagram if any name differs.

### 3️⃣ Sequence Diagram: Plan a Trip

```mermaid
sequenceDiagram
    actor User
    participant UI as Web UI
    participant API as Flask API
    participant TP as TripPlanner
    participant TC as TripCalculator
    participant FC as FeasibilityChecker
    participant TO as TripOptimizer

    User->>UI: Fill form and click Calculate
    UI->>API: POST /api/plan-trip
    API->>TP: create_plan(payload)
    TP->>TC: calculate(plan)
    TC-->>TP: CostBreakdown
    TP->>FC: check(plan)
    FC-->>TP: Within / Exact / Over Budget
    alt Over Budget
        TP->>TO: suggest(plan)
        TO-->>TP: ranked alternatives
    end
    TP-->>API: plan + optimization
    API-->>UI: JSON response
    UI-->>User: Status, costs, alternatives
    User->>UI: Confirm and Save
    UI->>UI: localStorage.setItem("slp_trips")
```

### 4️⃣ Activity Diagram: Budget Summary

```mermaid
flowchart TD
    A([Start]) --> B[Select month and budget type]
    B --> C[Enter total available PKR]
    C --> D[Add expense with planned limit]
    D --> E{"Valid category and amount?"}
    E -- No --> D
    E -- Yes --> F[Save to localStorage]
    F --> G[POST /api/budget-summary]
    G --> H[Group by category]
    H --> I{"Actual > planned?"}
    I -- Yes --> J[Flag OVERSPENT]
    I -- No --> K[Mark OK]
    J --> L[Compute savings percentage]
    K --> L
    L --> M{"Download PDF?"}
    M -- Yes --> N[Generate PDF report]
    M -- No --> O[Show summary table]
    N --> P([End])
    O --> P
```

### 5️⃣ Data Flow Diagram

```mermaid
flowchart LR
    U(["User"]) -->|form input| FE["Frontend (index.html)"]
    FE -->|JSON request| BE["Flask API"]
    BE -->|calls| SV["Services"]
    SV -->|read / atomic write| DB[("data/*.json")]
    SV -->|report data| PG["PDF Generator"]
    PG -->|PDF file| BE
    BE -->|JSON or PDF| FE
    FE <-->|slp_trips / slp_budget| LS[("LocalStorage")]
    FE -->|results| U
```

---

<a id="optimizer"></a>
## 🧠 Trip Optimization Engine

When a trip is **Over Budget**, `TripOptimizer` recalculates full costs across **five strategies** and filters out any option that still exceeds the budget.

| Priority | Strategy | Input Change | Optimization Logic | Expected Result |
| :-: | :-- | :-- | :-- | :-- |
| 1 | **Increase Budget** | Budget | Computes `total_cost - available_budget` shortfall | Budget amount needed |
| 2 | **Reduce Travellers** | Headcount | Steps `travellers - 1 … 1` to find the largest affordable group | Largest affordable group |
| 3 | **Reduce Duration** | Days & nights | Steps down `(days, nights)` pairs to find the longest affordable stay | Longest affordable stay |
| 4 | **Adjust Preferences** | Service, transport, hotel tiers | Tries Budget/Standard/Premium and transport/hotel tiers | Cheaper tier combination |
| 5 | **Change Destination** | Destination | Scans the 9 destinations of matching type within budget | Affordable destination |

```mermaid
flowchart LR
    A[Over Budget plan] --> S1[Increase budget]
    A --> S2[Reduce travellers]
    A --> S3[Reduce duration]
    A --> S4[Adjust tiers]
    A --> S5[Change destination]
    S1 & S2 & S3 & S4 & S5 --> F{"Total cost within budget?"}
    F -- Yes --> R[Ranked alternatives]
    F -- No --> X[Discard]
```

> **Cost disclaimer:** all figures in `data/destinations.json` are estimated planning averages in **PKR** (including a **10% contingency**) and are not guaranteed market rates.

---

<a id="oop"></a>
## 🧰 OOP Design & Python Collections

| Data Structure | Location | Purpose |
| :-- | :-- | :-- |
| `collections.namedtuple` | `models/trip.py` (`CostBreakdown`) | Immutable, memory-efficient trip cost components |
| `collections.Counter` | `services/budget_manager.py` | Aggregates actual spending per category |
| `collections.defaultdict` | `services/budget_manager.py` | Groups `Expense` objects by category |
| `collections.deque` | `services/trip_planner.py`, `services/budget_manager.py` | Bounded (`maxlen=25`) audit log of recent actions |

**OOP concepts used:** encapsulation (models + validation), abstraction (service classes), single responsibility (one service per concern), composition (`TripPlan` has `Destination` and `CostBreakdown`).

---

<a id="storage"></a>
## 💾 Web Dashboard & Storage Architecture

<div align="center">
<img src="docs/assets/tech-stack.svg" alt="Technology stack" width="90%"/>
</div>

```mermaid
flowchart LR
    B["Browser"] --> LS[("LocalStorage: slp_trips, slp_budget")]
    B --> F["Flask API"]
    F --> D1[("destinations.json")]
    F --> D2[("trips.json")]
    F --> D3[("budgets.json")]
    F --> D4[("reports_index.json")]
```

| Layer | Key / File | Role |
| :-- | :-- | :-- |
| Browser | `slp_trips` | Confirmed trips |
| Browser | `slp_budget` | Monthly expense log |
| Server | `destinations.json` | Destination dataset |
| Server | `trips.json` | Trip records |
| Server | `budgets.json` | Budget records |
| Server | `reports_index.json` | Index of generated reports |

Server JSON is written atomically through `utils/data_manager.py`, with recovery from corrupted files.

> 🔎 Confirm that all four JSON files are actually created by your code; remove any that are not.

### REST API

| Method | Endpoint | Purpose | Request Body | Response |
| :-: | :-- | :-- | :-- | :-- |
| GET | `/` | Web dashboard | – | HTML page |
| POST | `/api/plan-trip` | Calculate trip, feasibility, alternatives | Trip details (JSON) | Plan + optimization (JSON) |
| POST | `/api/trip-pdf` | Download confirmed trip PDF | Confirmed trip (JSON) | PDF file |
| POST | `/api/budget-summary` | Budget summary or budget PDF | Budget + expenses (JSON) | Summary JSON or PDF |

> 🔎 Add the exact JSON field names from `app.py` here as request/response examples.

---

<a id="structure"></a>
## 🗂️ Project Folder Structure

```text
python-smart-life-planner/
├── app.py                      # Flask web server & REST API
├── main.py                     # Interactive CLI menu
├── requirements.txt            # flask, reportlab, pytest
├── README.md
├── docs/
│   ├── assets/                 # SVG banner and diagrams
│   ├── demo.gif                # Live demo recording
│   └── screenshots/            # Output screenshots
├── config/developer.json       # Developer metadata for PDF & web footers
├── templates/index.html        # Responsive UI with localStorage
├── models/                     # destination, trip, expense, budget
├── services/                   # calculator, feasibility, optimizer, planner, budget, report
├── utils/                      # validators, calculations, data_manager
├── pdf/pdf_generator.py        # Multi-page ReportLab builder
├── data/destinations.json      # 9 destinations dataset
├── reports/.gitkeep            # PDF output directory
└── tests/                      # Pytest suite (8 test modules + conftest)
```

---

<a id="install"></a>
## 🚀 Installation & Execution

### Prerequisites
- Python **3.10+** (download from [python.org](https://www.python.org/downloads/) and tick *Add Python to PATH* on Windows)
- `pip` and (recommended) `venv`
- Git

### Step 1: Clone the repository
```bash
git clone https://github.com/ahmadshehbaz/python-smart-life-planner.git
cd python-smart-life-planner
```

### Step 2: Create and activate a virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4A: Run the Web App
```bash
python app.py
```
Open **http://127.0.0.1:5000** in your browser.

### Step 4B: Run the CLI App
```bash
python main.py
```

### Step 5: Run the tests
```bash
pytest -v
```

---

<a id="tests"></a>
## 🧪 Test Cases & Results

Tests live in `tests/` and use isolated `tmp_path` fixtures from `conftest.py`, so real data files are never touched.

> ⚠️ **Status: Not Executed.** The results below have not been produced yet. Run `pytest -v` and replace every "Not Executed" with the real result. Do not publish invented numbers.

### Test Scenarios by Module

| Test file | Area | Scenarios covered |
| :-- | :-- | :-- |
| `test_validators.py` | Input validation | Rejects negative budget, `nights > days`, invalid email/date, empty category |
| `test_trip_calculator.py` | Cost engine | Ceiling rooms (5 travellers / 2 per room = 3 rooms), 0-night trip gives `PKR 0.00` stay, 10% contingency |
| `test_feasibility_checker.py` | Boundary classifier | Cost `<` budget → Within, `==` → Exact, `>` → Over (to the exact rupee) |
| `test_trip_optimizer.py` | Alternatives | Only affordable options returned, each strategy recomputes cost |
| `test_trip_planner.py` | Workflow | Draft clone isolation, cancel keeps confirmed plan, itinerary length matches days |
| `test_budget_manager.py` | Budgeting | CRUD by unique ID, overspending flags, savings %, Counter/defaultdict grouping |
| `test_data_manager.py` | Persistence | Atomic write, corrupted JSON recovery |
| `test_pdf_generator.py` | PDF output | File created, non-empty, multi-page, footer present |

### Sample Test Case Table

| Test Case ID | Scenario | Input | Expected Output | Actual Output | Status |
|---|---|---|---|---|---|
| TC-001 | Valid trip calculation | Valid destination, 2 travellers, 3 days | Valid cost breakdown | Not Executed | Not Executed |
| TC-002 | Zero-night trip | 1 day, 0 nights | Accommodation cost = PKR 0 | Not Executed | Not Executed |
| TC-003 | Invalid traveller count | 0 travellers | Validation error | Not Executed | Not Executed |
| TC-004 | Over-budget trip | Budget below calculated cost | Over Budget classification | Not Executed | Not Executed |
| TC-005 | Expense overspending | Actual > Planned | Category flagged as overspent | Not Executed | Not Executed |

### Run & Capture Results

```bash
pytest -v --tb=short
```

Paste your real terminal output here after running it.

### Results Summary

| Metric | Result |
|---|---|
| Total Test Cases | Not Executed |
| Passed | Not Executed |
| Failed | Not Executed |
| Skipped | Not Executed |
| Overall Status | Not Executed |

![Pytest results](docs/screenshots/pytest-results.png)

---

<a id="screenshots"></a>
## 📸 Output & Screenshots

Save screenshots in `docs/screenshots/` using the filenames below (see also [`docs/screenshots/README.md`](docs/screenshots/README.md)).

### 🏔️ Trip Planner

| Step | Screenshot |
| :-- | :-- |
| 1. Trip input form | ![Trip form](docs/screenshots/01-trip-form.png) |
| 2. Within-budget result | ![Within budget](docs/screenshots/02-trip-within-budget.png) |
| 3. Over-budget result with smart alternatives | ![Over budget](docs/screenshots/03-trip-over-budget.png) |
| 4. Saved trips (localStorage) | ![Saved trips](docs/screenshots/04-saved-trips.png) |
| 5. Trip PDF report | ![Trip PDF](docs/screenshots/05-trip-pdf.png) |

### 💰 Budget Manager

| Step | Screenshot |
| :-- | :-- |
| 6. Budget setup & expense entry | ![Budget form](docs/screenshots/06-budget-form.png) |
| 7. Summary table with OVERSPENT flags | ![Budget summary](docs/screenshots/07-budget-summary.png) |
| 8. Budget PDF report | ![Budget PDF](docs/screenshots/08-budget-pdf.png) |

### 💻 CLI

| Step | Screenshot |
| :-- | :-- |
| 9. CLI main menu | ![CLI menu](docs/screenshots/09-cli-menu.png) |

### Sample Output

Replace this section with real output copied from the app or terminal. Do not use made-up figures.

---

<a id="tech"></a>
## 🛠️ Technologies Used

| Technology | Purpose |
| :-- | :-- |
| Python 3.10+ | Core programming |
| Flask | Web backend and REST API |
| HTML/CSS/JavaScript | Frontend |
| ReportLab | PDF generation |
| Pytest | Automated testing |
| JSON | Backend persistence |
| LocalStorage | Browser persistence |
| Mermaid | Technical diagrams in this README |

---

<a id="future"></a>
## 🔮 Limitations & Future Improvements

**Current limitations (implemented as-is):**
- Costs come from a static dataset, not live prices.
- No user accounts; data is per browser (`localStorage`) and per server (JSON files).
- JSON files are not a replacement for a database under heavy use.

**Proposed enhancements (not yet implemented):**
- Database integration and user authentication.
- Cloud synchronization.
- Public deployment (Render / PythonAnywhere).
- Interactive maps and live weather/fuel/travel pricing.
- Charts and advanced analytics for monthly spending.
- Urdu interface and a mobile application.

---

<a id="author"></a>
## 👨‍💻 Author

<div align="center">

**Ahmad Shehbaz**

[![GitHub](https://img.shields.io/badge/GitHub-ahmadshehbaz-181717?style=for-the-badge&logo=github)](https://github.com/ahmadshehbaz)
[![Repository](https://img.shields.io/badge/Repo-python--smart--life--planner-2D6A4F?style=for-the-badge&logo=github)](https://github.com/ahmadshehbaz/python-smart-life-planner)

📧 aw1032001@gmail.com

</div>

---

<div align="center">

⭐ If this project helped you, give the repository a star!

[⬆ Back to top](#top)

</div>
#   p y t h o n - s m a r t - l i f e - p l a n n e r  
 