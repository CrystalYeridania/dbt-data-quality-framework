# 🚀 dbt Data Quality Engineering Framework

> End-to-end Data Quality Framework built with **dbt Core**, **DuckDB**, **SQL**, **Python**, and **GitHub** following a professional development workflow.

---

## 📌 Overview

Data quality issues can propagate through analytics pipelines and generate incorrect business decisions.

This project demonstrates how to build a reusable Data Quality Framework using dbt to validate datasets, implement business rules, automate testing, and document data quality processes.

Instead of focusing only on SQL transformations, the project applies **Quality Engineering practices** to analytical data pipelines.

---

# 🏗️ Architecture

```text
CSV Sources
      │
      ▼
dbt Seeds
      │
      ▼
Staging Models
      │
      ▼
Intermediate Models
      │
      ▼
Mart Models
      │
      ▼
Generic Tests
Business Rule Tests
      │
      ▼
Data Quality Report
```

---

# 💻 Technology Stack

- dbt Core
- DuckDB
- SQL
- Python
- Git
- GitHub
- DBeaver

---

# 📂 Data Domains

This project validates data across multiple business domains.

| Domain | Description |
|---------|-------------|
| Customers | Customer information |
| Products | Product catalog |
| Orders | Customer orders |
| Payments | Payment transactions |
| Inventory | Product inventory |

---

# ✅ Data Quality Strategy

The framework combines multiple validation techniques.

### Built-in dbt Generic Tests

- not_null
- unique
- relationships
- accepted_values

### Custom Generic Tests

- positive_number

### Singular Tests

Business-specific SQL validations such as:

- Completed orders require successful payment
- Inventory cannot contain negative quantities
- Orders cannot reference discontinued products

---

# 📋 Business Rules

Examples of implemented business rules:

- Customer IDs cannot be null.
- Customer email addresses must be unique.
- Order status must be:
  - completed
  - pending
  - cancelled
- Product price must be greater than zero.
- Completed orders must have a successful payment.
- Inventory quantity cannot be negative.

---

# 📊 Documentation

The repository includes:

- Test Strategy
- Test Matrix
- Business Rules Catalog
- Data Quality Report

---

# ▶️ Running the Project

Install dependencies

```bash
pip install -r requirements.txt
```

Build the entire pipeline

```bash
dbt build --profiles-dir .
```

Generate documentation

```bash
dbt docs generate --profiles-dir .
```

Generate the Data Quality Report

```bash
python reports/generate_quality_report.py
```

---

# 📁 Project Structure

```text
dbt-data-quality-framework/

├── models/
│   ├── staging/
│   ├── intermediate/
│   └── marts/
│
├── macros/
├── tests/
├── seeds/
├── quality_rules/
├── reports/
├── documentation/
├── README.md
```

---

# 🎯 Learning Objectives

This project demonstrates knowledge of:

- Data Quality Engineering
- dbt Core
- SQL-based data validation
- Generic and Singular Tests
- Business Rule validation
- Git workflow (feature branches, pull requests, merge)
- Automated quality reporting
- Technical documentation

---

# 🚀 Future Improvements

- GitHub Actions CI/CD
- Automated dbt documentation publishing
- Support for additional warehouses
- Data freshness monitoring
- Data quality metrics dashboard

---

# 👩‍💻 Author

**Crystal Feliz Delgado**

Senior QA Automation Engineer

Focused on Quality Engineering, API Testing, Data Quality and Test Automation.