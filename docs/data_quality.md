# Data Quality Report

## Row counts (approx, 2026-11-25) 
order_items 3651, payments 1583, orders 1500, 
addresses 465, customers 310, products 48, categories 8

## Questions to check 
- payments (1583) > orders (1500): multiple payments per order or orphans?

## Business rules decided 
- discount_pct is a percentage(range 0 - 15), so line_amount = quantity * unit_price * (1 - discount_pct / 100)

## Issues found
### orders.status: inconsistent casing and spelling
- 'completed' (822), 'completed' (69), 'COMPLETE' (68) all mean completed
- Fix: lower(trim(status)), map 'complete' to 'completed'
- Impact: 137 orders (9%) would be missed in revenue queries if not cleaned

### payments: method and status values are clean
- 5 methods, 4 statuses(lowercase, consistent), total 1583 rows
- No cleaning needed on these columns
- Note: payments use 'successful', orders use 'completed'
- Success rate definition (decide): successful / all payments

### payments to orders integrity
- Orphan payments (no matching order): 0
- payments (1583) > orders (1500) because some orders have multiple payments

### order_items: future-dated updated_at
- Foung: N rows in shop.order_items have updated_at after today
    (max = 2026-12-13)

- Risk: a naive watermark would jump to the future date and skip genuinely new rows with earlier timestamps

- Handling: the watermark is capped at the pipeline run start time, so future dates cannot move it forward. These rows are re-read on each run, and the upsert (ON CONFLICT) prevents duplicates.