# Data Quality Report

Generated: 2026-08-05 11:52

## Framework summary

| Metric | Result |
|---|---:|
| Business rules | 9 |
| Implemented rules | 9 |
| Pending rules | 0 |
| Rule coverage | 100.0% |

## Rules by severity

| Severity | Rules |
|---|---:|
| Critical | 6 |
| High | 2 |
| Medium | 1 |

## Rules by domain

| Domain | Rules |
|---|---:|
| Inventory | 2 |
| Orders | 4 |
| Payments | 2 |
| Products | 1 |

## Rule catalog

| Rule ID | Title | Domain | Severity | Status |
|---|---|---|---|---|
| DQ-001 | Completed orders require a successful payment | orders | critical | implemented |
| DQ-002 | Order quantity must be positive | orders | critical | implemented |
| DQ-003 | Product prices must be positive | products | critical | implemented |
| DQ-004 | Inventory cannot be negative | inventory | critical | implemented |
| DQ-005 | Orders cannot have future dates | orders | medium | implemented |
| DQ-006 | Order status must use an approved value | orders | high | implemented |
| DQ-007 | Payment status must use an approved value | payments | high | implemented |
| DQ-008 | Payments must reference an existing order | payments | critical | implemented |
| DQ-009 | Inventory must reference an existing product | inventory | critical | implemented |

## Validation command

```powershell
dbt build --profiles-dir .
```

This report measures documented business-rule implementation coverage.

The actual pipeline execution status is validated separately by dbt.
