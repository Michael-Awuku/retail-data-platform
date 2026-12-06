# Data Quality Report

## Row counts (approx, 2026-11-25)
order_items 3651, payments 1583, orders 1500,
addresses 465, customers 310, products 48, categories 8

## Business rules decided
- discount_pct is a percentage (range 0 to 15), so
  line_amount = quantity * unit_price * (1 - discount_pct/100.0)

## Issues found

### 1. orders.status: inconsistent casing and spelling
- Values found: 'completed' (822), 'Completed' (69), 'COMPLETE' (68):
  all mean completed
- Fix: lower(trim(status)), with 'complete' mapped to 'completed'
- Impact: 137 orders (9%) would be missed in revenue queries if not cleaned

### 2. order_items: future-dated updated_at
- Found: some rows have updated_at after the run date
  (latest value seen: 2026-12-13). Exact row count: to be confirmed with
  `select count(*), min(updated_at), max(updated_at)
   from shop.order_items where updated_at > now();`
  (a later incremental run re-read 15 order_items rows, which is
  consistent with this.)
- Risk: a naive watermark would jump to the future date and skip genuinely
  new rows with earlier timestamps
- Handling in the extract step: the watermark is capped at the pipeline
  run start time. Future-dated rows are re-read each run, and the upsert
  (ON CONFLICT) prevents duplicates.
- Handling in dbt: the incremental fact model must filter on `loaded_at`,
  not on max(updated_at) (see `docs/schema_design.md`).

## Checks that passed
- payments to orders integrity: 0 orphan payments (every payment has an
  order)
- payments (1583) > orders (1500) because some orders have more than one
  payment
- payments values are clean: lowercase and consistent
- Loaded row counts in staging match the source for all 7 tables

## Expected values (for dbt accepted_values tests)
- orders.status after cleaning (6): completed, shipped, processing,
  cancelled, pending, refunded
- payments.payment_method (5): bank_transfer, card, pay_on_delivery,
  ussd, wallet
- payments.payment_status (4): successful, failed, pending, refunded

Payment status totals: successful 1222, failed 217, pending 85,
refunded 59.

## Not checked yet
- Nulls, duplicates, and negative or zero numbers in the other tables
- Whether orders.total_amount equals the sum of its order_items
