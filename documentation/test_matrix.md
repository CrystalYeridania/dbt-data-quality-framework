# Data Quality Test Matrix

| Rule ID | Dataset | Validation | Test type | Severity | Implementation |
|---|---|---|---|---|---|
| DQ-001 | Orders / Payments | Completed orders require successful payment | Singular | Critical | `assert_completed_orders_have_successful_payment.sql` |
| DQ-002 | Orders | Quantity must be greater than zero | Singular | Critical | `assert_positive_order_quantity.sql` |
| DQ-003 | Products | Price must be greater than zero | Singular | Critical | `assert_positive_product_prices.sql` |
| DQ-004 | Inventory | Stock cannot be negative | Singular | Critical | `assert_non_negative_inventory.sql` |
| DQ-005 | Orders | Order date cannot be in the future | Singular | Medium | `assert_no_future_orders.sql` |
| DQ-006 | Orders | Status must use approved values | Generic | High | `accepted_values` |
| DQ-007 | Payments | Status must use approved values | Generic | High | `accepted_values` |
| DQ-008 | Payments | Order must exist | Generic | Critical | `relationships` |
| DQ-009 | Inventory | Product must exist | Generic | Critical | `relationships` |