# Schema Design

## Grain
- fact_order_items: one row per product line on an order
- fact_payments: one row per payments attempt

## Fact: fact_order_items
order_item_id, order_id, customer_key, products_key, date_key, order_status, quantity, unit_price, discount_pct, line_amount, updated_at, loaded_at

## Fact: fact_payments
payments_id, order_id, customer_key, date_key,
payment_method, payment_status, amount, paid_at

## Dimensions
- dim_customer: customer_key, customer_id, first_name, last_name,
  email, phone, signup_date, is_active, city, state, country
  (address = default address only)

- dim_products: product_key, product_id, sku, product_name,
  category_name, unit_price, cost_price, is_active
- dim_date: date_key, full_date, day, month, quarter, year, weekday, is_weekend

## Businnes rules
- line_amount = quantity * unit_price * (1 - discount_pct / 100)
- order_status = lower(trim(status)), 'complete' mapped tp 'completed'
- One address per customer: is_default = true

## Load strategy
- Full load: categories, products, customers, addresses
- Incremental (watermark on updated_at): orders, order_items, payments