import time
from datetime import datetime, timezone

import psycopg2
from psycopg2.extras import execute_values

from db import source_conn, warehouse_conn
from logger import get_logger

log = get_logger()

CHUNK = 500
MAX_TRIES = 3
WAIT_SECONDS = 5
EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)

TABLES = {
    "orders": ("order_id", [
        "order_id", "customer_id", "shipping_address_id", "order_date",
        "status", "total_amount", "created_at", "updated_at"]),
    "order_items": ("order_item_id", [
        "order_item_id", "order_id", "product_id", "quantity",
        "unit_price", "discount_pct", "created_at", "updated_at"]),
    "payments": ("payment_id", [
        "payment_id", "order_id", "payment_method", "payment_status",
        "amount", "transaction_ref", "paid_at", "created_at", "updated_at"]),
}


def get_watermark(wh, table):
    cur = wh.cursor()
    cur.execute(
        "select last_updated_at from staging.etl_watermark where table_name = %s",
        (table,),
    )
    row = cur.fetchone()
    cur.close()
    return row[0] if row and row[0] else None


def save_watermark(wh, table, value):
    cur = wh.cursor()
    cur.execute(
        """
        insert into staging.etl_watermark (table_name, last_updated_at, last_run_at)
        values (%s, %s, now())
        on conflict (table_name) do update set
            last_updated_at = excluded.last_updated_at,
            last_run_at = now()
        """,
        (table, value),
    )
    cur.close()


def incremental_load(table):
    pk, cols = TABLES[table]
    col_list = ", ".join(cols)
    updated_idx = cols.index("updated_at")
    updates = ", ".join(f"{c} = excluded.{c}" for c in cols if c != pk)
    upsert = (
        f"insert into staging.{table} ({col_list}) values %s "
        f"on conflict ({pk}) do update set {updates}, _loaded_at = now()"
    )

    run_started = datetime.now(timezone.utc)
    rows_read = 0
    with warehouse_conn() as wh:
        mark = get_watermark(wh, table) or EPOCH
        newest = mark
        log.info("start incremental load: %s, watermark=%s", table, mark)

        with source_conn() as src:
            src_cur = src.cursor(name=f"cur_{table}")  # server-side cursor
            src_cur.itersize = CHUNK
            src_cur.execute(
                f"select {col_list} from shop.{table} "
                f"where updated_at >= %s order by updated_at",
                (mark,),
            )
            wh_cur = wh.cursor()
            while True:
                chunk = src_cur.fetchmany(CHUNK)
                if not chunk:
                    break
                execute_values(wh_cur, upsert, chunk)
                rows_read += len(chunk)
                newest = max(newest, max(r[updated_idx] for r in chunk))
            wh_cur.close()
            src_cur.close()

        new_mark = min(newest, run_started)
        save_watermark(wh, table, new_mark)

    log.info("done incremental load: %s, rows read=%d, rows loaded=%d, new watermark=%s",
             table, rows_read, rows_read, new_mark)

    rows_read = 0
    with warehouse_conn() as wh:
        mark = get_watermark(wh, table) or EPOCH
        newest = mark
        log.info("start incremental load: %s, watermark=%s", table, mark)

        with source_conn() as src:
            src_cur = src.cursor(name=f"cur_{table}")  # server-side cursor
            src_cur.itersize = CHUNK
            src_cur.execute(
                f"select {col_list} from shop.{table} "
                f"where updated_at >= %s order by updated_at",
                (mark,),
            )
            wh_cur = wh.cursor()
            while True:
                chunk = src_cur.fetchmany(CHUNK)
                if not chunk:
                    break
                execute_values(wh_cur, upsert, chunk)
                rows_read += len(chunk)
                newest = max(newest, max(r[updated_idx] for r in chunk))
            wh_cur.close()
            src_cur.close()

        save_watermark(wh, table, min(newest, run_started))

    log.info("done incremental load: %s, rows read=%d, rows loaded=%d, new watermark=%s",
             table, rows_read, rows_read, newest)


def run_with_retry(table):
    for attempt in range(1, MAX_TRIES + 1):
        try:
            incremental_load(table)
            return True
        except psycopg2.OperationalError as e:
            log.warning("connection problem on %s (attempt %d/%d): %s",
                        table, attempt, MAX_TRIES, str(e).strip())
            if attempt < MAX_TRIES:
                time.sleep(WAIT_SECONDS)
        except Exception:
            log.exception("FAILED incremental load: %s", table)
            return False
    log.error("gave up on %s after %d attempts", table, MAX_TRIES)
    return False


if __name__ == "__main__":
    for table in TABLES:
        run_with_retry(table)

        run_started = datetime.now(timezone.utc)