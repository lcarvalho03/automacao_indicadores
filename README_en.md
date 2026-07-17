# 📈 Retail Store Performance Automation

**Overview**

An end-to-end automation pipeline that calculates daily and yearly performance indicators for a multi-store retail chain, then automatically distributes personalized reports to each store manager and a consolidated ranking to senior leadership — replacing what was previously a manual, time-consuming daily task.

**Business Context**

In a retail chain with multiple store locations, each store manager needs a quick daily snapshot of their store's performance compared to both daily and annual targets. Meanwhile, leadership needs a broader view — ranking all stores against each other to identify top and bottom performers. Manually compiling and distributing this information every morning doesn't scale well across dozens of locations.

**Solution**

This project automates the full workflow:
- Consolidates sales data across all stores from a shared dataset
- Calculates key performance indicators **per store**, both for the most recent day and cumulatively for the year:
  - Revenue vs. target
  - Product diversity (number of distinct products sold)
  - Average ticket per sale
- Generates a personalized "One Page" summary for each store manager, sent directly in the body of an automated email, with visual indicators (✅/❌) showing whether each target was met
- Attaches each store's detailed sales data as an Excel file to that store's email only — ensuring managers only see their own store's data
- Sends a separate executive summary email to leadership, highlighting the best/worst performing store of the day and of the year, with full rankings attached
- Automatically archives each store's daily report into a dated backup folder, building a historical record over time

**Tech Stack**
- Python 3.x
- pandas — data aggregation and KPI calculations
- pathlib — automated folder/file organization for backups
- openpyxl — Excel report generation
- smtplib — automated, targeted email distribution

**Key Design Decisions**
- Followed **PEP 8** style guidelines throughout
- Applied **SOLID principles** — separated indicator calculation, report generation, file management, and email delivery into distinct, single-responsibility components
- Used `pathlib` for safe, cross-platform path handling instead of manual string concatenation
- Designed the email distribution logic to ensure strict data segregation — each manager only receives their own store's data

**What I Learned**
- Practical use of pandas for multi-level aggregation (daily vs. yearly KPIs) grouped by store
- Automating targeted, personalized bulk communication securely
- Structuring a multi-step business automation pipeline using SOLID principles for maintainability

---

*Developed as part of my continued studies in Python automation and backend development.*

## 🛠️ Architecture and Best Practices

This project was developed with a strong focus on maintainability, readability, and extensibility, applying the following software engineering principles:

### 📐 SOLID Principles
To ensure a clean and decoupled architecture, the project structure strictly adheres to SOLID principles, with a particular emphasis on:
*   **Single Responsibility Principle (SRP):** Classes and functions have well-defined scopes and a single reason to change (e.g., clear separation between business logic and data persistence).
*   **Open/Closed Principle (OCP) & Dependency Inversion Principle (DIP):** Leveraged abstract base classes (`abc` module) and interfaces to allow new features to be added via extension without modifying the core codebase.

### ♻️ DRY (Don't Repeat Yourself)
*   Centralized repetitive logic, such as exception handling, database connections, and validations, into shared utility modules.
*   Utilized inheritance, composition, and decorators for efficient code reuse.

### 🐍 Code Style (PEP 8)
The entire codebase was written strictly following the **PEP 8** style guide guidelines:
*   Standardized naming conventions: `snake_case` for functions/variables and `PascalCase` for classes.
*   Clean import organization and consistent spacing to ensure maximum readability.
*   *(Optional)* Code formatted and linted using tools like `Black`, `Flake8`, or `Ruff`.
