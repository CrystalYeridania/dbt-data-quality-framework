# Data Quality Test Strategy

## 1. Purpose

This project validates the reliability of e-commerce data before it is consumed
by analytical models and executive dashboards.

The framework combines dbt generic tests, singular SQL tests, business-rule
documentation, defect analysis, and automated pipeline execution.

## 2. Scope

The current scope covers:

- Customers
- Products
- Orders
- Payments
- Inventory
- Sales mart

## 3. Quality dimensions

### Completeness

Required values must not be null.

Examples:

- customer_id
- order_id
- payment_id
- stock_quantity

### Uniqueness

Business and technical keys must not be duplicated.

Examples:

- customer_id
- product_id
- order_id
- payment_id
- inventory_id

### Validity

Values must respect approved formats, ranges, and business domains.

Examples:

- Positive order quantities
- Positive product prices
- Non-negative inventory
- Approved order and payment statuses
- No future order dates

### Integrity

References between datasets must point to existing records.

Examples:

- Orders must reference existing customers
- Orders must reference existing products
- Payments must reference existing orders
- Inventory must reference existing products

### Consistency

Related records must agree with each other.

Example:

- Completed orders must have a successful payment

## 4. Test types

### Built-in generic tests

Used for common validations:

- not_null
- unique
- relationships
- accepted_values

### Singular tests

Used for business-specific validations that return invalid records.

Examples:

- Completed orders without successful payments
- Negative inventory
- Future orders
- Non-positive product prices

## 5. Execution

Run the complete framework with:

```powershell
dbt build --profiles-dir .