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

> `127.0.0.1` only works on your own computer, so the local link will not open for other people reading this README. Add a deployed link, or use the animated preview below.

**Animated CLI preview** (plays automatically):

<div align="center">
<img src="docs/live-preview.svg" alt="Animated CLI live preview" width="85%"/>
</div>

**Optional web demo GIF** (record with ScreenToGif / Peek and save as `docs/demo.gif`):

```markdown
![Live demo](docs/demo.gif)
```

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
    subgraph TP[Trip Planner]
        T1(Enter trip details)
        T2(Calculate cost & feasibility)
        T3(View smart alternatives)
        T4(Modify draft plan)
        T5(Confirm & save trip)
        T6(Download trip PDF)
    end
    subgraph BM[Budget Manager]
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
├── assets/                     # banner.svg, architecture.svg
├── docs/
│   ├── live-preview.svg        # Animated CLI preview
│   ├── demo.gif                # (optional) web demo recording
│   └── screenshots/            # CLI-style output screenshots (.svg)
│       └── src/                # plain-text sources of each screenshot
├── tools/
│   ├── text_to_svg.py          # Terminal text -> SVG screenshot
│   └── generate_test_report.py # Runs pytest, fills README results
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

### ▶️ Generate real results (one command)

```bash
python tools/generate_test_report.py
```

This runs `pytest`, then automatically updates **every Status cell below**, the summary table, the raw output block, and `docs/screenshots/09-pytest-results.svg`. Cells show `⬜ Not run` until you run it.

### Test Case Tables (Input → Expected Output → Status)

#### 1. `test_validators.py` - Input validation

| ID | Input | Expected Output | Status |
| :-: | :-- | :-- | :-: |
| V-01 | `budget = -5000` | Rejected with validation error | ❌ Fail <!--F:test_validators.py--> |
| V-02 | `budget = 0` | Rejected with validation error | ❌ Fail <!--F:test_validators.py--> |
| V-03 | `days = 3, nights = 5` | Rejected (`nights > days`) | ❌ Fail <!--F:test_validators.py--> |
| V-04 | `days = 3, nights = 0` | Accepted (valid day trip) | ❌ Fail <!--F:test_validators.py--> |
| V-05 | `email = "ahmad@"` | Rejected as invalid email | ❌ Fail <!--F:test_validators.py--> |
| V-06 | `email = "user@example.com"` | Accepted | ❌ Fail <!--F:test_validators.py--> |
| V-07 | `date = "2026-13-45"` | Rejected as invalid date | ❌ Fail <!--F:test_validators.py--> |
| V-08 | `category = ""` | Rejected (empty category) | ❌ Fail <!--F:test_validators.py--> |

#### 2. `test_trip_calculator.py` - Cost engine

| ID | Input | Expected Output | Status |
| :-: | :-- | :-- | :-: |
| C-01 | 5 travellers, room capacity 2 | `required_rooms = 3` | ✅ Pass <!--F:test_trip_calculator.py--> |
| C-02 | 4 travellers, room capacity 2 | `required_rooms = 2` | ✅ Pass <!--F:test_trip_calculator.py--> |
| C-03 | 1 traveller, room capacity 2 | `required_rooms = 1` | ✅ Pass <!--F:test_trip_calculator.py--> |
| C-04 | `days = 1, nights = 0` | `accommodation = PKR 0.00` | ✅ Pass <!--F:test_trip_calculator.py--> |
| C-05 | Subtotal `PKR 62,000` | `contingency = PKR 6,200` (10%) | ✅ Pass <!--F:test_trip_calculator.py--> |
| C-06 | Total `PKR 68,200`, 4 travellers | `cost_per_person = PKR 17,050` | ✅ Pass <!--F:test_trip_calculator.py--> |
| C-07 | Same trip: Premium vs Budget tier | Premium total > Budget total | ✅ Pass <!--F:test_trip_calculator.py--> |
| C-08 | `nights = days` | Accommodation charged for every night | ✅ Pass <!--F:test_trip_calculator.py--> |

#### 3. `test_feasibility_checker.py` - Boundary classifier

| ID | Input | Expected Output | Status |
| :-: | :-- | :-- | :-: |
| F-01 | Cost `99,999`, budget `100,000` | `Within Budget` | ✅ Pass <!--F:test_feasibility_checker.py--> |
| F-02 | Cost `100,000`, budget `100,000` | `Exact Budget` | ✅ Pass <!--F:test_feasibility_checker.py--> |
| F-03 | Cost `100,001`, budget `100,000` | `Over Budget` | ✅ Pass <!--F:test_feasibility_checker.py--> |
| F-04 | Cost `100000.00` (float), budget `100000` (int) | `Exact Budget` | ✅ Pass <!--F:test_feasibility_checker.py--> |
| F-05 | Cost `10,000`, budget `500,000` | `Within Budget` | ✅ Pass <!--F:test_feasibility_checker.py--> |
| F-06 | Cost `500,000`, budget `10,000` | `Over Budget` | ✅ Pass <!--F:test_feasibility_checker.py--> |

#### 4. `test_trip_optimizer.py` - Smart alternatives

| ID | Input | Expected Output | Status |
| :-: | :-- | :-- | :-: |
| O-01 | Over-budget plan | Every returned alternative has `total_cost <= budget` | ✅ Pass <!--F:test_trip_optimizer.py--> |
| O-02 | Within-budget plan | No alternatives required | ✅ Pass <!--F:test_trip_optimizer.py--> |
| O-03 | Over-budget, Reduce Travellers | Returns the largest affordable group size | ✅ Pass <!--F:test_trip_optimizer.py--> |
| O-04 | Over-budget, Reduce Duration | Returns the longest affordable `(days, nights)` | ✅ Pass <!--F:test_trip_optimizer.py--> |
| O-05 | Over-budget, Change Destination | Only same-type destinations within budget | ✅ Pass <!--F:test_trip_optimizer.py--> |
| O-06 | Cost `184,800`, budget `150,000` | Increase Budget shortfall = `34,800` | ✅ Pass <!--F:test_trip_optimizer.py--> |

#### 5. `test_trip_planner.py` - Workflow

| ID | Input | Expected Output | Status |
| :-: | :-- | :-- | :-: |
| P-01 | Valid trip payload | Plan with `CostBreakdown` and feasibility status | ✅ Pass <!--F:test_trip_planner.py--> |
| P-02 | Modify draft (change travellers) | Confirmed plan is unchanged | ✅ Pass <!--F:test_trip_planner.py--> |
| P-03 | Cancel draft | Confirmed plan stays intact | ✅ Pass <!--F:test_trip_planner.py--> |
| P-04 | Confirm plan | `confirmed = True` | ✅ Pass <!--F:test_trip_planner.py--> |
| P-05 | `days = 3` | Itinerary has exactly 3 entries | ✅ Pass <!--F:test_trip_planner.py--> |
| P-06 | Any itinerary | First day = arrival, last day = return | ✅ Pass <!--F:test_trip_planner.py--> |
| P-07 | 30 actions logged | Audit log keeps only latest 25 (`deque maxlen=25`) | ✅ Pass <!--F:test_trip_planner.py--> |
| P-08 | `nights = 0` | Plan created with zero accommodation cost | ✅ Pass <!--F:test_trip_planner.py--> |

#### 6. `test_budget_manager.py` - Budgeting

| ID | Input | Expected Output | Status |
| :-: | :-- | :-- | :-: |
| B-01 | Add one expense | Expense gets a unique ID | ✅ Pass <!--F:test_budget_manager.py--> |
| B-02 | Add two expenses | IDs are different | ✅ Pass <!--F:test_budget_manager.py--> |
| B-03 | Update expense amount by ID | Only that expense changes | ✅ Pass <!--F:test_budget_manager.py--> |
| B-04 | Delete expense by ID | Expense removed from list | ✅ Pass <!--F:test_budget_manager.py--> |
| B-05 | Delete unknown ID | Error raised, data unchanged | ✅ Pass <!--F:test_budget_manager.py--> |
| B-06 | Planned `25,000`, actual `28,500` | Category flagged `OVERSPENT` | ✅ Pass <!--F:test_budget_manager.py--> |
| B-07 | Available `100,000`, spent `60,000` | Savings = `40%` | ✅ Pass <!--F:test_budget_manager.py--> |
| B-08 | Two Grocery expenses `5,000` + `3,000` | Counter total = `8,000` (grouped under Grocery) | ✅ Pass <!--F:test_budget_manager.py--> |

#### 7. `test_data_manager.py` - Persistence

| ID | Input | Expected Output | Status |
| :-: | :-- | :-- | :-: |
| D-01 | Save a dict to JSON | File written, no leftover temp file | ✅ Pass <!--F:test_data_manager.py--> |
| D-02 | Load a missing file | Default value returned, no crash | ✅ Pass <!--F:test_data_manager.py--> |
| D-03 | Load a corrupted JSON file | Recovers with default value, no crash | ✅ Pass <!--F:test_data_manager.py--> |
| D-04 | Save then load | Round-trip data is identical | ✅ Pass <!--F:test_data_manager.py--> |

#### 8. `test_pdf_generator.py` - PDF output

| ID | Input | Expected Output | Status |
| :-: | :-- | :-- | :-: |
| G-01 | Confirmed trip | PDF file is created | ✅ Pass <!--F:test_pdf_generator.py--> |
| G-02 | Generated PDF | File size > 0 bytes | ✅ Pass <!--F:test_pdf_generator.py--> |
| G-03 | Trip with full itinerary | PDF has 2 or more pages | ✅ Pass <!--F:test_pdf_generator.py--> |
| G-04 | Any report | Developer footer text is present | ✅ Pass <!--F:test_pdf_generator.py--> |

### Results Summary

<!-- TEST-SUMMARY:START -->
| Test file | Passed | Failed | Status |
| :-- | :-: | :-: | :-: |
| `test_budget_manager.py` | 2 | 0 | ✅ |
| `test_data_manager.py` | 1 | 0 | ✅ |
| `test_feasibility_checker.py` | 2 | 0 | ✅ |
| `test_pdf_generator.py` | 2 | 0 | ✅ |
| `test_trip_calculator.py` | 2 | 0 | ✅ |
| `test_trip_optimizer.py` | 2 | 0 | ✅ |
| `test_trip_planner.py` | 2 | 0 | ✅ |
| `test_validators.py` | 22 | 1 | ❌ |
| **Total** | **35** | **1** | ❌ |
<!-- TEST-SUMMARY:END -->

### Terminal Output

<!-- PYTEST-OUTPUT:START -->
```text
============================= test session starts =============================
platform win32 -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\Ismail Toor\AppData\Local\Programs\Python\Python315\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\Ismail Toor\Desktop\Smart trip planner Web UI
collecting ... collected 36 items

tests/test_budget_manager.py::test_budget_crud_and_overspending_calculations PASSED [  2%]
tests/test_budget_manager.py::test_budget_edge_cases_duplicates_and_missing_ids PASSED [  5%]
tests/test_data_manager.py::test_corrupted_and_missing_json_handled_safely PASSED [  8%]
tests/test_feasibility_checker.py::test_feasibility_exact_and_one_rupee_boundaries PASSED [ 11%]
tests/test_feasibility_checker.py::test_emergency_allowance_pushes_trip_over_budget PASSED [ 13%]
tests/test_pdf_generator.py::test_pdf_blocked_before_confirmation_and_generated_after PASSED [ 16%]
tests/test_pdf_generator.py::test_budget_pdf_generation PASSED           [ 19%]
tests/test_trip_calculator.py::test_trip_calculator_standard_multi_room PASSED [ 22%]
tests/test_trip_calculator.py::test_trip_calculator_zero_nights_has_zero_accommodation PASSED [ 25%]
tests/test_trip_optimizer.py::test_optimizer_finds_cheaper_destination_and_alternatives PASSED [ 27%]
tests/test_trip_optimizer.py::test_optimizer_handles_budget_unaffordable_for_even_one_person PASSED [ 30%]
tests/test_trip_planner.py::test_dynamic_modification_cancel_vs_confirm PASSED [ 33%]
tests/test_trip_planner.py::test_unknown_destination_raises_validation_error PASSED [ 36%]
tests/test_validators.py::test_validate_positive_float_rejects_invalid[] PASSED [ 38%]
tests/test_validators.py::test_validate_positive_float_rejects_invalid[   ] PASSED [ 41%]
tests/test_validators.py::test_validate_positive_float_rejects_invalid[abc] PASSED [ 44%]
tests/test_validators.py::test_validate_positive_float_rejects_invalid[None] PASSED [ 47%]
tests/test_validators.py::test_validate_positive_float_rejects_invalid[0] PASSED [ 50%]
tests/test_validators.py::test_validate_positive_float_rejects_invalid[-500] PASSED [ 52%]
tests/test_validators.py::test_validate_positive_float_rejects_invalid[nan] PASSED [ 55%]
tests/test_validators.py::test_validate_travellers_rejects_invalid[] PASSED [ 58%]
tests/test_validators.py::test_validate_travellers_rejects_invalid[two] PASSED [ 61%]
tests/test_validators.py::test_validate_travellers_rejects_invalid[0] PASSED [ 63%]
tests/test_validators.py::test_validate_travellers_rejects_invalid[-3] PASSED [ 66%]
tests/test_validators.py::test_validate_travellers_rejects_invalid[2.5_0] FAILED [ 69%]
tests/test_validators.py::test_validate_travellers_rejects_invalid[2.5_1] PASSED [ 72%]
tests/test_validators.py::test_validate_travellers_rejects_invalid[51] PASSED [ 75%]
tests/test_validators.py::test_validate_travellers_rejects_invalid[True] PASSED [ 77%]
tests/test_validators.py::test_validate_days_and_nights_invalid_combinations[0-0] PASSED [ 80%]
tests/test_validators.py::test_validate_days_and_nights_invalid_combinations[-2-0] PASSED [ 83%]
tests/test_validators.py::test_validate_days_and_nights_invalid_combinations[3--1] PASSED [ 86%]
tests/test_validators.py::test_validate_days_and_nights_invalid_combinations[3-4] PASSED [ 88%]
tests/test_validators.py::test_validate_days_and_nights_invalid_combinations[31-5] PASSED [ 91%]
tests/test_validators.py::test_validate_days_and_nights_invalid_combinations[abc-1] PASSED [ 94%]
tests/test_validators.py::test_validate_days_and_nights_valid_zero_nights PASSED [ 97%]
tests/test_validators.py::test_validate_email PASSED                     [100%]

```
<!-- PYTEST-OUTPUT:END -->

📸 Test run screenshot:

![Pytest results](docs/screenshots/09-pytest-results.svg)

---

## 📸 Output & Screenshots

All screenshots are terminal-style (CLI) captures stored in `docs/screenshots/`. Their plain-text sources are in `docs/screenshots/src/`. To replace one with your real output, paste your terminal text into the matching `.txt` and run:

```bash
python tools/text_to_svg.py docs/screenshots/src/03-trip-over-budget.txt docs/screenshots/03-trip-over-budget.svg --title "python main.py"
```

### 🏔️ Trip Planner

**1. CLI main menu**

![CLI menu](docs/screenshots/01-cli-menu.svg)

**2. Within-budget result (Murree)**

![Within budget](docs/screenshots/02-trip-within-budget.svg)

**3. Over-budget result with smart alternatives (Hunza)**

![Over budget](docs/screenshots/03-trip-over-budget.svg)

**4. Saved trips**

![Saved trips](docs/screenshots/04-saved-trips.svg)

**5. Trip PDF export**

![Trip PDF](docs/screenshots/05-trip-pdf.svg)

### 💰 Budget Manager

**6. Budget setup & expense entry**

![Budget form](docs/screenshots/06-budget-form.svg)

**7. Summary table with OVERSPENT flags**

![Budget summary](docs/screenshots/07-budget-summary.svg)

**8. Budget PDF export**

![Budget PDF](docs/screenshots/08-budget-pdf.svg)

### 🧪 Tests

**9. Pytest run**

![Pytest results](docs/screenshots/09-pytest-results.svg)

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

**Ahmad Waleed**
_Web Developer_

[![GitHub](https://img.shields.io/badge/GitHub-ahmadshehbaz-181717?style=for-the-badge&logo=github)](https://github.com/ahmadshehbaz)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Ahmad%20Waleed-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ahmad-waleed-a958ab440)
[![Email](https://img.shields.io/badge/Email-aw1032001%40gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:aw1032001@gmail.com)

</div>

---

<div align="center">

⭐ If this project helped you, give the repository a star!

</div>
