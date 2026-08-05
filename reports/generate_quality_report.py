from __future__ import annotations

from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any

import yaml


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RULES_FILE = PROJECT_ROOT / "quality_rules" / "data_quality_rules.yml"
OUTPUT_FILE = PROJECT_ROOT / "reports" / "DATA_QUALITY_REPORT.md"


def load_rules() -> list[dict[str, Any]]:
    if not RULES_FILE.exists():
        raise FileNotFoundError(f"Rules file not found: {RULES_FILE}")

    with RULES_FILE.open("r", encoding="utf-8") as file:
        content = yaml.safe_load(file) or {}

    rules = content.get("rules", [])

    if not isinstance(rules, list):
        raise ValueError("'rules' must be a list.")

    return rules


def normalize(value: Any) -> str:
    return str(value or "unknown").strip().lower()


def generate_report(rules: list[dict[str, Any]]) -> str:
    total = len(rules)

    statuses = Counter(
        normalize(rule.get("status"))
        for rule in rules
    )

    severities = Counter(
        normalize(rule.get("severity"))
        for rule in rules
    )

    domains = Counter(
        normalize(rule.get("domain"))
        for rule in rules
    )

    implemented = statuses.get("implemented", 0)
    pending = statuses.get("pending", 0)
    coverage = (implemented / total * 100) if total else 0.0

    severity_rows = [
        f"| {severity.title()} | {count} |"
        for severity, count in sorted(severities.items())
    ]

    domain_rows = [
        f"| {domain.title()} | {count} |"
        for domain, count in sorted(domains.items())
    ]

    rule_rows = [
        "| {id} | {title} | {domain} | {severity} | {status} |".format(
            id=rule.get("id", ""),
            title=rule.get("title", ""),
            domain=rule.get("domain", ""),
            severity=rule.get("severity", ""),
            status=rule.get("status", ""),
        )
        for rule in rules
    ]

    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    lines = [
        "# Data Quality Report",
        "",
        f"Generated: {generated_at}",
        "",
        "## Framework summary",
        "",
        "| Metric | Result |",
        "|---|---:|",
        f"| Business rules | {total} |",
        f"| Implemented rules | {implemented} |",
        f"| Pending rules | {pending} |",
        f"| Rule coverage | {coverage:.1f}% |",
        "",
        "## Rules by severity",
        "",
        "| Severity | Rules |",
        "|---|---:|",
        *severity_rows,
        "",
        "## Rules by domain",
        "",
        "| Domain | Rules |",
        "|---|---:|",
        *domain_rows,
        "",
        "## Rule catalog",
        "",
        "| Rule ID | Title | Domain | Severity | Status |",
        "|---|---|---|---|---|",
        *rule_rows,
        "",
        "## Validation command",
        "",
        "```powershell",
        "dbt build --profiles-dir .",
        "```",
        "",
        "This report measures documented business-rule implementation coverage.",
        "",
        "The actual pipeline execution status is validated separately by dbt.",
        "",
    ]

    return "\n".join(lines)


def main() -> None:
    rules = load_rules()
    report = generate_report(rules)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(report, encoding="utf-8")

    print(f"Quality report generated: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()