# Task List

One task per line. Some people may take two. Create one GitHub Issue per
task (title = ID + task), and people assign themselves in GitHub. Do not
put names in this file, so it never causes merge conflicts.

**Phases:** do Phase 1 first. A task can start when everything in its
"Needs" column is merged into `main`.

Reference docs: `docs/schema_design.md`, `docs/data_quality.md`.

## Extract and load (25 pts + 10 pts reliability)

| ID | Task | Files | Needs | Done when |
|----|------|-------|-------|-----------|
| E1 | Wrong-password failure test and evidence | `docs/run_evidence.md` | none | Log lines pasted for the failure and the recovery run |
| E2 | Dropped-connection test (wifi off mid-run) and evidence | `docs/run_evidence.md` | none | Retry warnings (attempt 1/3) pasted, recovery shown |
| E3 | `src/main.py` that runs full load, then incremental load | `src/main.py` | none | `python src\main.py` loads all 7 tables and logs it |
| E4 | Create and share the staging dump for the team | none (not in Git) | none | `staging_dump.sql` shared privately, restore tested |

## dbt (25 pts)

| ID | Task | Files | Needs | Done when |
|----|------|-------|-------|-----------|
| D1 | dbt project setup: init, `profiles.yml` using env vars, `sources.yml` for the 7 staging tables | `dbt_project/` | E4 | `dbt debug` passes and sources are declared |
| D2 | `stg_customers` and `stg_addresses` | `models/staging/` | D1 | Clean text, trim, correct types, models run |
| D3 | `stg_products` and `stg_categories` | `models/staging/` | D1 | Models run |
| D4 | `stg_orders` (clean status: lowercase, "complete" becomes "completed") | `models/staging/` | D1 | Six statuses only: completed, shipped, processing, cancelled, pending, refunded |
| D5 | `stg_order_items` with `line_amount = quantity * unit_price * (1 - discount_pct/100.0)` | `models/staging/` | D1 | Model runs, amounts check out on a sample |
| D6 | `stg_payments` | `models/staging/` | D1 | Model runs |
| D7 | Seed: state-to-region mapping CSV | `seeds/` | D1 | `dbt seed` loads it |
| D8 | `dim_date` | `models/marts/` | D1 | One row per date, with day, month, quarter, year, weekday, is_weekend |
| D9 | `dim_customer` (one row per customer, default address only, surrogate key, uses the seed) | `models/marts/` | D2, D7 | 310 rows, no duplicate customers |
| D10 | `dim_product` (joins category name, surrogate key) | `models/marts/` | D3 | 48 rows |
| D11 | `fact_order_items` as an **incremental** model | `models/marts/` | D4, D5, D8, D9, D10 | 3,651 rows, keys join to all dims, uses `is_incremental()` on `updated_at` |
| D12 | `fact_payments` | `models/marts/` | D4, D6, D8, D9 | 1,583 rows |
| D13 | Tests part 1: `not_null` and `unique` on all primary and surrogate keys | `models/**/*.yml` | D9, D10, D11 | `dbt test` passes |
| D14 | Tests part 2: `relationships` (fact to dims) and `accepted_values` (statuses, payment methods) | `models/**/*.yml` | D11, D12 | At least 8 tests total, all passing |
| D15 | `dbt docs generate` and lineage graph screenshot | `docs/lineage.png` | D11, D12 | Screenshot saved and linked in README |

## SQL analysis (10 pts)

Save all five in `sql/analysis_queries.sql`, each with a one-line
interpretation. Everyone writes in their own section to avoid conflicts.

| ID | Task | Needs | Done when |
|----|------|-------|-----------|
| S1 | Monthly revenue and change vs previous month (CTE + `LAG`) | D11 | Query runs on analytics tables |
| S2 | Top 5 products by revenue within each category (window ranking) | D10, D11 | Query runs |
| S3 | Customer lifetime value with Gold/Silver/Bronze tiers (`CASE` or `NTILE`) | D9, D11 | Query runs |
| S4 | Payment success rate by payment method (write the definition used) | D12 | Query runs |
| S5 | New vs returning customers per month | D9, D11 | Query runs |

## Documentation and demo (20+ pts)

| ID | Task | Files | Needs | Done when |
|----|------|-------|-------|-----------|
| P1 | Warehouse ERD in Mermaid | `docs/warehouse_erd.md` | none | Shows fact, dims and keys, renders on GitHub |
| P2 | Architecture diagram image | `docs/architecture.png` | none | Source > staging > dbt > analytics |
| P3 | README: setup, how to run, option chosen (Python) and why, embeds the ERD | `README.md` | P1, P2 | A stranger can follow it |
| P4 | Data quality report: add checks for nulls, duplicates, negative numbers, future dates on every table | `docs/data_quality.md` | none | Every problem has "how we handled it" |
| P5 | Fresh-clone test of the whole project from the README | none | P3, D15 | Works on a clean folder, issues reported |
| P6 | Demo script and rehearsal (5 to 10 minutes) | `docs/demo_notes.md` | P5 | Rehearsed once, timed |

## Suggested order

1. **Now:** E1-E4, P1, P2, P4 (nobody is blocked).
2. **Next:** D1, then D2-D8 in parallel.
3. **Then:** D9-D12, and S1-S5 can start drafting against the column names
   in `docs/schema_design.md`.
4. **Last:** D13-D15, P3, P5, P6.

Note: some of these (for example D13 and D14) depend on the same `.yml`
files. Agree who owns each `.yml` file before you start, to avoid conflicts.
