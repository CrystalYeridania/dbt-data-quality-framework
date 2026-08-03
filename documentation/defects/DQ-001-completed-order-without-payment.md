# Defect DQ-001 — Completed order without successful payment

## Summary

A completed order did not have a related successful payment.

## Affected record

- Order ID: 1005
- Order status: completed
- Payment status: failed

## Expected result

Every completed order must have at least one payment with status `success`.

## Actual result

Order 1005 had status `completed`, but its related payment had status `failed`.

## Detection

The defect was detected by:

`tests/assert_completed_orders_have_successful_payment.sql`

## Business impact

The organization could report revenue that was not successfully collected.

Possible consequences include:

- Incorrect revenue dashboards
- Financial reconciliation differences
- Incorrect commission calculations
- Misleading executive reports

## Root cause

The order and payment statuses were inconsistent in the source datasets.

## Resolution

The source payment status was reviewed and corrected to match the actual
payment outcome.

## Regression validation

The seed was reloaded and the complete dbt test suite was executed again.