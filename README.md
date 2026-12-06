# Retail Data Platform

A data pipeline that copies a retail shop database (Supabase, read-only)
into a local PostgreSQL warehouse, keeps it up to date with incremental
loads, and is designed to be modelled as a star schema for analytics.

## Project status (honest summary)

| Area | Status |
|------|--------|
| Source exploration and data quality findings | Done (`docs/data_quality.md`) |
| Star schema design | Done (`docs/schema_design.md`, `docs/warehouse_erd.md`) |
| Staging tables in the warehouse | Done (`sql/warehouse_ddl.sql`) |
| Extract and load (full + incremental) | Done (`src/`) |
| Reliability: logging, retries, failure handling | Done, evidence in `docs/run_evidence.md` |
| dbt transformations and tests | **Not built yet** |
| Analytics tables (star schema built in the warehouse) | **Not built yet** |
| SQL analysis queries | **Drafted, not yet executed** (`sql/analysis_queries.sql`) |

dbt models and the analysis queries were not completed before the
deadline. The design they depend on is documented, and the draft queries
are written against that design.

## Architecture

```
Supabase (shop schema, read-only)
        |
        |  Python: full load (small tables) + incremental load (large tables)
        v
Local PostgreSQL: retail_dw
   staging schema   (raw copies, cleaned later)
        |
        |  dbt (planned)
        v
   analytics schema (star schema: facts + dimensions)
        |
        v
SQL analysis queries
```

## Source data

Seven tables in the `shop` schema: `customers`, `addresses`, `categories`,
`products`, `orders`, `order_items`, `payments`
(310 / 465 / 8 / 48 / 1,500 / 3,651 / 1,583 rows).

## How the loads work

- **Language / tools:** Python 3.12, psycopg2, python-dotenv.
- **Full load** (`src/full_load.py`): `categories`, `products`,
  `customers`, `addresses`. Small tables, copied completely each run.
- **Incremental load** (`src/incremental_load.py`): `orders`,
  `order_items`, `payments`.
  - Reads only rows where `updated_at >= watermark`.
  - The watermark per table is stored in `staging.etl_watermark`.
  - Reads in chunks of 500 rows using a server-side cursor.
  - Upserts with `INSERT ... ON CONFLICT DO UPDATE`, so re-running never
    creates duplicates (idempotent).
  - Retries up to 3 times, 5 seconds apart, on connection errors.
  - The watermark is capped at the run start time, because the source has
    rows with `updated_at` in the future (see data quality notes).
- **Logging:** every run writes start, finish, rows read, rows loaded and
  failures to `logs/pipeline.log` (not committed to Git).
  Selected log lines are copied into `docs/run_evidence.md`.
- **Connections:** `src/db.py` opens and always closes connections, which
  matters because the source pool is shared.

Proof of incremental behaviour: the first run read 1,500 / 3,651 / 1,583
rows (orders / order_items / payments); a later run read only about 15
`order_items` and 10 `payments`, with no change in staging row counts.

## Data model (design)

Grain: `fact_order_items` is one row per product line on an order;
`fact_payments` is one row per payment. Dimensions: `dim_customer`,
`dim_product`, `dim_date`. See `docs/schema_design.md` and
`docs/warehouse_erd.md`.

Business rules decided from the data:
- `line_amount = quantity * unit_price * (1 - discount_pct / 100.0)`
  (`discount_pct` ranges 0 to 15, so it is a percentage).
- `orders.status` has inconsistent spelling (`completed`, `Completed`,
  `COMPLETE`): cleaned with `lower(trim(status))`, mapping `complete` to
  `completed`.
- One address per customer in `dim_customer`: the default address.

## Data quality highlights

- Order status spelled three ways for the same state (137 rows affected).
- `order_items` has rows with `updated_at` in the future (watermark risk).
- `payments` is clean (5 methods, 4 statuses) and has no orphan rows.
Full report: `docs/data_quality.md`.

## How to run

1. Python 3.12 and PostgreSQL installed.
2. Create the environment:
   ```
   py -3.12 -m venv .venv
   .venv\Scripts\activate
   python -m pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in the source credentials and
   your local warehouse details (use `127.0.0.1` if `localhost` fails).
4. Create a database named `retail_dw`, then run `sql/warehouse_ddl.sql`
   in it.
5. Load the data:
   ```
   python src\full_load.py
   python src\incremental_load.py
   ```
6. Run `incremental_load.py` again: it should read only a few rows.

## Repository layout

```
src/          db.py, logger.py, full_load.py, incremental_load.py
sql/          warehouse_ddl.sql, analysis_queries.sql (draft)
docs/         data_quality.md, schema_design.md, warehouse_erd.md,
              run_evidence.md
.env.example  template for credentials (never commit .env)
```

## Known limitations and next steps

- Build the dbt project (staging models, dimensions, facts, tests).
- Execute and validate the analysis queries on the built star schema.
- Add a single `main.py` entry point that runs all loads.
- Test failure scenarios beyond the code error already recorded.
