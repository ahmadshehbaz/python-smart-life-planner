<div align="center">

<img src="assets/banner.svg" alt="Smart Life Planner banner" width="100%"/>

# 🧭 Smart Life Planner
### Pakistan Trip Planner & Monthly Budget Manager (Web + CLI)

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20App-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![ReportLab](https://img.shields.io/badge/PDF-ReportLab-D9383A?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](https://www.reportlab.com/)
[![Pytest](https://img.shields.io/badge/Tests-Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![Storage](https://img.shields.io/badge/Storage-LocalStorage%20%26%20JSON-2D6A4F?style=for-the-badge&logo=json&logoColor=white)](#-web-dashboard--storage-architecture)

**A full-stack Python & Flask planning suite with dynamic travel cost optimization, household & personal finance tracking, browser `localStorage` persistence, and automated multi-page PDF reports.**

[🌐 Live Preview](#-live-preview) · [📂 Repository](https://github.com/ahmadshehbaz/python-smart-life-planner) · [🧪 Test Results](#-test-cases--results) · [📸 Screenshots](#-output--screenshots)

</div>

---

## 📋 Table of Contents
1. [Problem Statement & Overview](#-problem-statement--overview)
2. [Topic Key Points](#-topic-key-points)
3. [Live Preview](#-live-preview)
4. [Core Features](#-core-features)
5. [System Architecture](#-system-architecture)
6. [UML Diagrams](#-uml-diagrams)
7. [Trip Optimization Engine](#-trip-optimization-engine)
8. [OOP Design & Python Collections](#-oop-design--python-collections)
9. [Web Dashboard & Storage Architecture](#-web-dashboard--storage-architecture)
10. [Project Folder Structure](#-project-folder-structure)
11. [Installation & Execution](#-installation--execution)
12. [Test Cases & Results](#-test-cases--results)
13. [Output & Screenshots](#-output--screenshots)
14. [Future Improvements](#-future-improvements)
15. [Author](#-author)

---

## 🎯 Problem Statement & Overview

Planning domestic tours across Pakistan and managing monthly expenses often fails because of hidden cost multipliers: hotel room capacity limits, missing emergency reserves, and untracked category overspending.

**Smart Life Planner** solves both problems with two modules sharing one Object-Oriented Python engine:

| Module | What it does |
| :-- | :-- |
| 🏔️ **Pakistan Trip Planner** | Calculates travel budgets across **9 destinations**, checks feasibility to the exact rupee, builds day-wise itineraries, and ranks alternatives when a plan is over budget. |
| 💰 **Monthly Budget Manager** | Tracks **Home & Kitchen** and **Personal Finance** budgets, detects category-level and overall overspending, computes savings ratio, and exports PDF statements. |

---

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

## 🌐 Live Preview

| Environment | Link | Notes |
| :-- | :-- | :-- |
| 🖥️ Local server | **http://127.0.0.1:5000** | Active after running `python app.py` |
| ☁️ Hosted demo | _Add your deployed URL here (Render / PythonAnywhere / Railway)_ | Optional |

> `127.0.0.1` only works on your own computer, so the local link will not open for other people reading this README. Add a deployed link or the demo GIF below for public preview.

**Demo GIF (record with ScreenToGif / Peek and save as `docs/demo.gif`):**

![Live demo](docs/demo.gif)

---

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

## 🏗️ System Architecture

<div align="center">
<img src="assets/architecture.svg" alt="Layered architecture diagram" width="100%"/>
</div>

---

## 📐 UML Diagrams

> GitHub renders the Mermaid blocks below automatically.

### 1️⃣ Use Case Diagram

```mermaid
flowchart LR
    U([👤 User])
    subgraph Trip Planner
        T1(Enter trip details)
        T2(Calculate cost & feasibility)
        T3(View smart alternatives)
        T4(Modify draft plan)
        T5(Confirm & save trip)
        T6(Download trip PDF)
    end
    subgraph Budget Manager
        B1(Select budget template)
        B2(Add / update / delete expense)
        B3(View overspending & savings)
        B4(Download budget PDF)
        B5(Reset data)
    end
    U --> T1 & T2 & T3 & T4 & T5 & T6
    U --> B1 & B2 & B3 & B4 & B5
    T2 -.includes.-> T3
    T5 -.extends.-> T6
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
        +calculate(plan) CostBreakdown
    }
    class FeasibilityChecker {
        +check(plan) str
    }
    class TripOptimizer {
        +suggest(plan) list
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

    User->>UI: Fill form & click Calculate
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
    User->>UI: Confirm & Save
    UI->>UI: localStorage.setItem("slp_trips")
```

### 4️⃣ Activity Diagram: Budget Summary

```mermaid
flowchart TD
    A([Start]) --> B[Select month & budget type]
    B --> C[Enter total available PKR]
    C --> D[Add expense with planned limit]
    D --> E{Valid category & amount?}
    E -- No --> D
    E -- Yes --> F[Save to localStorage]
    F --> G[POST /api/budget-summary]
    G --> H[Group by category]
    H --> I{Actual > planned?}
    I -- Yes --> J[Flag OVERSPENT]
    I -- No --> K[Mark OK]
    J --> L[Compute savings %]
    K --> L
    L --> M{Download PDF?}
    M -- Yes --> N[Generate PDF report]
    M -- No --> O[Show summary table]
    N --> P([End])
    O --> P
```

---

## 🧠 Trip Optimization Engine

When a trip is **Over Budget**, `TripOptimizer` recalculates full costs across **five strategies** and filters out any option that still exceeds the budget.

| Priority | Strategy | Logic | What changes |
| :-: | :-- | :-- | :-- |
| 1 | **Increase Budget** | Computes `total_cost - available_budget` shortfall | Budget requirement |
| 2 | **Reduce Travellers** | Steps `travellers - 1 … 1` to find the largest affordable group | Headcount |
| 3 | **Reduce Duration** | Steps down `(days, nights)` pairs to find the longest affordable stay | Days & nights |
| 4 | **Adjust Preferences** | Tries Budget/Standard/Premium, transport and hotel tiers | Service tiers |
| 5 | **Change Destination** | Scans all 9 destinations of matching type within budget | Destination |

```mermaid
flowchart LR
    A[Over Budget plan] --> S1[Increase budget]
    A --> S2[Reduce travellers]
    A --> S3[Reduce duration]
    A --> S4[Adjust tiers]
    A --> S5[Change destination]
    S1 & S2 & S3 & S4 & S5 --> F{Total cost ≤ budget?}
    F -- Yes --> R[Ranked alternatives]
    F -- No --> X[Discard]
```

> **Cost disclaimer:** all figures in `data/destinations.json` are estimated planning averages in **PKR** (including a **10% contingency**) and are not guaranteed market rates.

---

## 🧰 OOP Design & Python Collections

| Data Structure | Location | Purpose |
| :-- | :-- | :-- |
| `collections.namedtuple` | `models/trip.py` (`CostBreakdown`) | Immutable, memory-efficient trip cost components |
| `collections.Counter` | `services/budget_manager.py` | Aggregates actual spending per category |
| `collections.defaultdict` | `services/budget_manager.py` | Groups `Expense` objects by category |
| `collections.deque` | `services/trip_planner.py`, `budget_manager.py` | Bounded (`maxlen=25`) audit log of recent actions |

**OOP concepts used:** encapsulation (models + validation), abstraction (service classes), single responsibility (one service per concern), composition (`TripPlan` has `Destination` and `CostBreakdown`).

---

## 💾 Web Dashboard & Storage Architecture

- **Browser `localStorage`:** keys `slp_trips` (confirmed trips) and `slp_budget` (monthly expense log) for instant reload persistence.
- **Server JSON (`data/`):** atomic, corruption-safe records (`destinations.json`, `trips.json`, `budgets.json`, `reports_index.json`) used for backend processing and PDFs.

| Endpoint | Method | Purpose |
| :-- | :-: | :-- |
| `/` | GET | Web dashboard |
| `/api/plan-trip` | POST | Calculate trip, feasibility, alternatives |
| `/api/trip-pdf` | POST | Download confirmed trip PDF |
| `/api/budget-summary` | POST | Budget summary or budget PDF |

---

## 🗂️ Project Folder Structure

```text
python-smart-life-planner/
├── app.py                      # Flask web server & REST API
├── main.py                     # Interactive CLI menu
├── requirements.txt            # flask, reportlab, pytest
├── README.md
├── assets/                     # SVG banner & architecture diagram
├── docs/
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

## 🚀 Installation & Execution

### Prerequisites
- Python **3.10+**
- `pip` and (recommended) `venv`
- Git

### Step 1: Clone the repository
```bash
git clone https://github.com/ahmadshehbaz/python-smart-life-planner.git
cd python-smart-life-planner
```

### Step 2: Create a virtual environment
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

## 🧪 Test Cases & Results

Tests live in `tests/` and use isolated `tmp_path` fixtures from `conftest.py`, so real data files are never touched.

### Test Case Matrix

| Test file | Area | Sample cases verified |
| :-- | :-- | :-- |
| `test_validators.py` | Input validation | Rejects negative budget, `nights > days`, invalid email/date, empty category |
| `test_trip_calculator.py` | Cost engine | Ceiling rooms (5 travellers / 2 per room = 3 rooms), 0-night trip gives `PKR 0.00` stay, 10% contingency |
| `test_feasibility_checker.py` | Boundary classifier | Cost `<` budget → Within, `==` → Exact, `>` → Over (to the exact rupee) |
| `test_trip_optimizer.py` | Alternatives | Only affordable options returned, each strategy recomputes cost |
| `test_trip_planner.py` | Workflow | Draft clone isolation, cancel keeps confirmed plan, itinerary length matches days |
| `test_budget_manager.py` | Budgeting | CRUD by unique ID, overspending flags, savings %, Counter/defaultdict grouping |
| `test_data_manager.py` | Persistence | Atomic write, corrupted JSON recovery |
| `test_pdf_generator.py` | PDF output | File created, non-empty, multi-page, footer present |

### Run & Capture Results

```bash
pytest -v --tb=short
```

Paste your real terminal output below (replace this block):

```text
============================= test session starts =============================
platform ... -- Python 3.x, pytest-x.x
collected N items

tests/test_validators.py ........                                       [ xx%]
tests/test_trip_calculator.py ........                                  [ xx%]
tests/test_feasibility_checker.py ......                                [ xx%]
tests/test_trip_optimizer.py ......                                     [ xx%]
tests/test_trip_planner.py ........                                     [ xx%]
tests/test_budget_manager.py ........                                   [ xx%]
tests/test_data_manager.py ....                                         [ xx%]
tests/test_pdf_generator.py ....                                        [100%]

============================== N passed in X.XXs ==============================
```

### Results Summary (fill after running)

| Test file | Passed | Failed | Status |
| :-- | :-: | :-: | :-: |
| `test_validators.py` | – | – | ⬜ |
| `test_trip_calculator.py` | – | – | ⬜ |
| `test_feasibility_checker.py` | – | – | ⬜ |
| `test_trip_optimizer.py` | – | – | ⬜ |
| `test_trip_planner.py` | – | – | ⬜ |
| `test_budget_manager.py` | – | – | ⬜ |
| `test_data_manager.py` | – | – | ⬜ |
| `test_pdf_generator.py` | – | – | ⬜ |
| **Total** | **–** | **–** | ⬜ |

Replace ⬜ with ✅ once a file passes.

📸 Test run screenshot: `docs/screenshots/pytest-results.png`

![Pytest results](docs/screenshots/pytest-results.png)

---

## 📸 Output & Screenshots

Save screenshots in `docs/screenshots/` using the names below so the images appear automatically.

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

### Sample Output (text)

```text
Status: Over Budget | Total Cost: PKR XX,XXX (Per Person: PKR XX,XXX) | Rooms: 1

Smart Alternatives (Within Budget):
 [Reduce Duration]    ... — PKR XX,XXX
 [Adjust Preferences] ... — PKR XX,XXX
 [Change Destination] ... — PKR XX,XXX
```

---

## 🔮 Future Improvements
- Deploy a public demo (Render / PythonAnywhere).
- User accounts and cloud sync.
- Live weather and fuel-price integration.
- Charts for monthly spending trends.
- Urdu language interface.

---

## 👨‍💻 Author

<div align="center">

**Ahmad Shehbaz**

[![GitHub](https://img.shields.io/badge/GitHub-ahmadshehbaz-181717?style=for-the-badge&logo=github)](https://github.com/ahmadshehbaz)

📧 Email: _add your email_ (same as `config/developer.json`)

</div>

---

<div align="center">

⭐ If this project helped you, give the repository a star!

</div>
