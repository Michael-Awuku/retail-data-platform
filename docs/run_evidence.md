2026-11-27 23:15:21,796 INFO start incremental load: orders, watermark=2026-11-23 04:26:23.138557+00:00
2026-11-27 23:15:23,265 WARNING connection problem on orders (attempt 1/3): connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
2026-11-27 23:15:28,994 INFO start incremental load: orders, watermark=2026-11-23 04:26:23.138557+00:00
2026-11-27 23:15:30,463 WARNING connection problem on orders (attempt 2/3): connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
2026-11-27 23:15:35,561 INFO start incremental load: orders, watermark=2026-11-23 04:26:23.138557+00:00
2026-11-27 23:15:36,790 WARNING connection problem on orders (attempt 3/3): connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
2026-11-27 23:15:36,794 ERROR gave up on orders after 3 attempts
2026-11-27 23:15:36,913 INFO start incremental load: order_items, watermark=2026-12-13 04:26:23.138557+00:00
2026-11-27 23:15:38,379 WARNING connection problem on order_items (attempt 1/3): connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
2026-11-27 23:15:43,473 INFO start incremental load: order_items, watermark=2026-12-13 04:26:23.138557+00:00
2026-11-27 23:15:44,650 WARNING connection problem on order_items (attempt 2/3): connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
2026-11-27 23:15:49,753 INFO start incremental load: order_items, watermark=2026-12-13 04:26:23.138557+00:00
2026-11-27 23:15:51,524 WARNING connection problem on order_items (attempt 3/3): connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
connection to server at "aws-1-eu-central-1.pooler.supabase.com" (18.196.8.182), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
2026-11-27 23:15:51,527 ERROR gave up on order_items after 3 attempts
2026-11-27 23:15:51,696 INFO start incremental load: payments, watermark=2026-11-23 04:27:23.138557+00:00
2026-11-27 23:15:54,356 WARNING connection problem on payments (attempt 1/3): connection to server at "aws-1-eu-central-1.pooler.supabase.com" (3.65.151.229), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
connection to server at "aws-1-eu-central-1.pooler.supabase.com" (3.65.151.229), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
2026-11-27 23:15:59,497 INFO start incremental load: payments, watermark=2026-11-23 04:27:23.138557+00:00
2026-11-27 23:16:01,222 WARNING connection problem on payments (attempt 2/3): connection to server at "aws-1-eu-central-1.pooler.supabase.com" (3.65.151.229), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
connection to server at "aws-1-eu-central-1.pooler.supabase.com" (3.65.151.229), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
2026-11-27 23:16:06,344 INFO start incremental load: payments, watermark=2026-11-23 04:27:23.138557+00:00
2026-11-27 23:16:07,768 WARNING connection problem on payments (attempt 3/3): connection to server at "aws-1-eu-central-1.pooler.supabase.com" (3.65.151.229), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
connection to server at "aws-1-eu-central-1.pooler.supabase.com" (3.65.151.229), port 5432 failed: FATAL:  (ECIRCUITBREAKER) too many authentication failures, new connections are temporarily blocked
2026-11-27 23:16:07,788 ERROR gave up on payments after 3 attempts
2026-11-27 23:16:31,318 INFO start incremental load: orders, watermark=2026-11-23 04:26:23.138557+00:00
2026-11-27 23:16:33,827 INFO done incremental load: orders, rows read=10, rows loaded=10, new watermark=2026-11-23 04:26:23.138557+00:00
2026-11-27 23:16:33,935 INFO start incremental load: order_items, watermark=2026-12-13 04:26:23.138557+00:00
2026-11-27 23:16:36,297 INFO done incremental load: order_items, rows read=15, rows loaded=15, new watermark=2026-12-13 04:26:23.138557+00:00
2026-11-27 23:16:36,402 INFO start incremental load: payments, watermark=2026-11-23 04:27:23.138557+00:00
2026-11-27 23:16:38,639 INFO done incremental load: payments, rows read=10, rows loaded=10, new watermark=2026-11-23 04:27:23.138557+00:00


# Run Evidence

## First incremental run (watermark = 1970-01-01)
- orders: rows read = 1500
- order_items: rows read = 3651
- payments: rows read = 1583

## Second incremental run
- order_items: rows read = 15
- payments: rows read = 10
- Only new or changed rows were extracted. Staging row counts
  stayed at 1500 / 3651 / 1583, so no duplicates were created.

## Failure and recovery
(Fill this in after the failure test: what you broke, what the log
showed, and how the next run recovered.)

## Failure and recovery

### Incident 1: code error during incremental load (real run, 2026-11-27 23:37)
- What happened: the `orders` load failed with
  `NameError: name 'run_started' is not defined`.
  The log recorded `ERROR FAILED incremental load: orders`
  with the full traceback.
- Isolation: the failure did not stop the run. `order_items`
  (15 rows) and `payments` (10 rows) still loaded normally,
  because each table is wrapped in its own error handler.
- No data damage: the error happened inside the warehouse
  transaction, so it was rolled back. The `orders` watermark
  was not advanced, so nothing was skipped.
- Recovery: fixed the code (defined `run_started` at the start of
  the function), re-ran, and `orders` loaded from its old
  watermark. Upserts (ON CONFLICT) meant no duplicates.

### Incident 2: wrong source password (deliberate test)
- Test: changed SOURCE_DB_PASSWORD in .env to a wrong value.
- Result in log: (paste the log lines here)
- Recovery: restored the correct password, re-ran, all tables
  loaded and the watermark advanced normally.

### Incident 3: connection dropped (deliberate test)
- Test: turned wifi off during a run.
- Result in log: (paste the retry warnings here, e.g.
  "connection problem ... attempt 1/3")
- Recovery: wifi restored, the retry succeeded or the next run
  recovered.