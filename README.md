<div align="center">

# 🧭 Smart Life Planner
### Pakistan Trip Planner & Monthly Budget Manager (Web + CLI)

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20App-000000?style=for-the-badge&logo=flask&logoColor=white)](http://127.0.0.1:5000)
[![ReportLab](https://img.shields.io/badge/PDF-ReportLab-D9383A?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](https://www.reportlab.com/)
[![Pytest](https://img.shields.io/badge/Tests-Passing%20(Pytest)-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![Storage](https://img.shields.io/badge/Storage-LocalStorage%20%26%20JSON-2D6A4F?style=for-the-badge&logo=json&logoColor=white)](#)

**A full-stack Python & Flask personal planning suite featuring dynamic travel cost optimization, household & personal finance tracking, browser `localStorage` persistence, and automated multi-page PDF reporting.**

[🌐 Launch Local Web App (`http://127.0.0.1:5000`)](http://127.0.0.1:5000) · [📂 View Repository](https://github.com/ahmadshehbaz/python-smart-life-planner) · [🧪 Test Suite](#-pytest-automated-test-suite)

</div>

---

## 📋 Table of Contents
- [🎯 Problem Statement & Overview](#-problem-statement--overview)
- [🌐 Web Dashboard & LocalStorage Architecture](#-web-dashboard--localstorage-architecture)
- [✨ Core Features](#-core-features)
- [🧠 Intelligent Trip Optimization Engine](#-intelligent-trip-optimization-engine)
- [🗂️ Project Folder Structure](#️-project-folder-structure)
- [🏗️ OOP Design & Python Collections](#️-oop-design--python-collections)
- [🚀 Installation & Execution](#-installation--execution)
- [🧪 Pytest Automated Test Suite](#-pytest-automated-test-suite)
- [📄 PDF Generation & Developer Config](#-pdf-generation--developer-config)
- [👨‍💻 Author](#-author)

---

## 🎯 Problem Statement & Overview

Planning domestic tours across Pakistan and managing monthly personal or household expenses frequently break down due to hidden cost multipliers—such as hotel room capacity limits, mandatory emergency reserves, and untracked category overspending.

**Smart Life Planner** solves both challenges through two tightly integrated modules backed by a shared Object-Oriented Python engine:
1. **🏔️ Pakistan Trip Planner:** Calculates multi-variable travel budgets across **9 Pakistani destinations**, validates feasibility to the exact rupee, generates day-wise itineraries, and dynamically computes ranked alternatives when a plan exceeds budget.
2. **💰 Monthly Budget Manager:** Tracks **Home & Kitchen** and **Personal Finance** budgets, detects category-level and overall overspending, computes savings ratios, and exports audited PDF statements.

---

## 🌐 Web Dashboard & LocalStorage Architecture

- **Local Live Server URL:** [`http://127.0.0.1:5000`](http://127.0.0.1:5000) *(Active when running `python app.py`)*
- **Dual Persistence Layer:**
  - **Browser `localStorage`:** Saves confirmed trips (`slp_trips`) and monthly expense logs (`slp_budget`) directly inside the user's browser for instant offline access across page reloads.
  - **Server-Side JSON (`data/`):** Maintains atomic, corruption-safe JSON records (`destinations.json`, `trips.json`, `budgets.json`, `reports_index.json`) for backend processing and PDF generation.

---

## ✨ Core Features

### 🏔️ Module 1: Pakistan Trip Planner
- **9 Curated Destinations:** Murree, Nathiagali, Swat, Kalam, Hunza, Skardu, Naran, Lahore, and Islamabad.
- **Independent Days & Nights Logic:** Supports **0-night same-day excursions** with `PKR 0.00` accommodation charges while enforcing `0 <= nights <= days`.
- **Ceiling Room Allocation:** Automatically computes required rooms via $\lceil \text{travellers} \div \text{room\_capacity} \rceil$.
- **Safe Draft Modifications:** Modify budget, group size, duration, destination, or tiers on a cloned draft—cancelling leaves the confirmed plan untouched.
- **Dynamic Day-Wise Itinerary:** Adapts arrival, sightseeing, local highlights, and return legs to the exact number of days and nights.

### 💰 Module 2: Monthly Budget Manager
- **Pre-Built Templates + Custom Categories:**
  - *Home & Kitchen:* Grocery, Electricity, Gas, Water, Internet, Rent, Kitchen Supplies, Medical Expenses, Transportation, Emergency Savings, Other.
  - *Personal Finance:* Cosmetics & Personal Care, Fitness & Gym, Health & Medical, Shopping, Clothing, Food & Restaurants, Transportation, Education, Entertainment, Investments & Savings, Other.
- **Full Expense CRUD:** Record, update, delete, and group expenses by category with unique IDs and date validation.
- **Real-Time Overspending & Savings Analytics:** Flags any category exceeding its planned limit, calculates unallocated funds, and tracks net savings percentage.

---

## 🧠 Intelligent Trip Optimization Engine

When a trip is classified as **Over Budget**, `TripOptimizer` never relies on hardcoded suggestions. It recalculates full costs across four algorithmic strategies and **filters out any option exceeding the available budget**:

| Priority Strategy | Optimization Logic | What Changes |
| :--- | :--- | :--- |
| **1. Increase Budget** | Computes exact `total_cost - available_budget` shortfall | Budget requirement |
| **2. Reduce Travellers** | Iterates downward (`travellers - 1` to `1`) to find maximum affordable group size | Group headcount |
| **3. Reduce Duration** | Steps down `(days, nights)` pairs to find longest affordable stay | Days & nights |
| **4. Adjust Preferences** | Evaluates supported `Budget/Standard/Premium`, transport, and hotel tiers | Service tiers |
| **5. Change Destination** | Scans all 9 destinations matching destination type within budget | Destination city |

> **Cost Disclaimer:** All figures in `data/destinations.json` are estimated planning averages in **PKR** (with a **10% emergency contingency reserve**) and do not represent guaranteed market rates.

---

## 🗂️ Project Folder Structure

```text
python-smart-life-planner/
├── app.py                      # Flask web server & REST API endpoints
├── main.py                     # Interactive CLI menu application
├── requirements.txt            # Python dependencies (flask, reportlab, pytest)
├── .gitignore                  # Excludes caches, venv, and private generated files
├── README.md                   # Project documentation
├── config/
│   └── developer.json          # Developer metadata rendered in PDF & web footers
├── templates/
│   └── index.html              # Responsive Web UI with browser localStorage
├── models/
│   ├── __init__.py
│   ├── destination.py          # Destination dataclass with schema validation
│   ├── trip.py                 # TripPlan model & CostBreakdown namedtuple
│   ├── expense.py              # Expense record model
│   └── budget.py               # Monthly Budget model
├── services/
│   ├── __init__.py
│   ├── trip_calculator.py      # Multi-tier PKR trip cost engine
│   ├── feasibility_checker.py  # Exact/Within/Over budget boundary classifier
│   ├── trip_optimizer.py       # Dynamic over-budget alternative ranker
│   ├── trip_planner.py         # Trip workflow, cloning, and itinerary builder
│   ├── budget_manager.py       # Monthly budget & expense manager
│   └── report_generator.py     # Terminal & structured report formatter
├── utils/
│   ├── __init__.py
│   ├── validators.py           # Strict input, date, email, and boundary validators
│   ├── calculations.py         # Ceiling division, currency rounding, PKR formatting
│   └── data_manager.py         # Atomic JSON persistence & corruption recovery
├── pdf/
│   ├── __init__.py
│   └── pdf_generator.py        # Multi-page ReportLab PDF builder with footers
├── data/
│   └── destinations.json       # Structured dataset of 9 Pakistani destinations
├── reports/
│   └── .gitkeep                # Output directory for confirmed PDF reports
└── tests/
    ├── conftest.py             # Reusable Pytest fixtures & isolated tmp_path env
    ├── test_validators.py
    ├── test_trip_calculator.py
    ├── test_feasibility_checker.py
    ├── test_trip_optimizer.py
    ├── test_trip_planner.py
    ├── test_budget_manager.py
    ├── test_data_manager.py
    └── test_pdf_generator.py