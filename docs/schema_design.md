# Schema Design

## Final names (use these everywhere: models, tests, ERD, docs)

| Object | Name | Key |
|--------|------|-----|
| Fact | `fact_order_items` | `order_item_id` (PK) |
| Fact | `fact_payments` | `payment_id` (PK) |
| Dimension | `dim_customer` | `customer_key` |
| Dimension | `dim_product` | `product_key` |
| Dimension | `dim_date` | `date_key` |

Foreign keys in the facts: `customer_key`, `product_key`, `date_key`.
Names are singular (`dim_product`, not `dim_products`; `product_key`,
not `products_key`; `payment_id`, not `payments_id`).

## Grain
- `fact_order_items`: one row per product line on an order
- `fact_payments`: one row per payment attempt

## Fact: fact_order_items
order_item_id, order_id, customer_key, product_key, date_key,
order_status, quantity, unit_price, discount_pct,
line_amount, updated_at, loaded_at

## Fact: fact_payments
payment_id, order_id, customer_key, date_key,
payment_method, payment_status, amount, paid_at

## Dimensions
- dim_customer: customer_key, customer_id, first_name, last_name,
  email, phone, signup_date, is_active, city, state, country
  (address = default address only)
- dim_product: product_key, product_id, sku, product_name,
  category_name, unit_price, cost_price, is_active
- dim_date: date_key, full_date, day, month, quarter, year,
  weekday, is_weekend

## Business rules
- line_amount = quantity * unit_price * (1 - discount_pct/100.0)
- order_status = lower(trim(status)), with 'complete' mapped to 'completed'
- One address per customer: is_default = true

## Load strategy
- Full load: categories, products, customers, addresses
- Incremental (watermark on updated_at): orders, order_items, payments

## Incremental dbt model rule (important)
`updated_at` in the source contains future dates (see
`docs/data_quality.md`). Do NOT filter an incremental dbt model on
`max(updated_at)` of the fact table: it would jump past real new rows.
Filter on `loaded_at` (when the row arrived in staging, taken from
`staging._loaded_at`) and set `unique_key` so changed rows are updated:

```
{{ config(materialized='incremental', unique_key='order_item_id') }}
...
{% if is_incremental() %}
where loaded_at > (select max(loaded_at) from {{ this }})
{% endif %}
```
