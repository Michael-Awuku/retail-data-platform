from psycopg2.extras import execute_values

from db import source_conn, warehouse_conn
from logger import get_logger

log = get_logger()

# table: (primary key, columns to copy)
TABLES = {
    "categories": ("category_id", [
        "category_id", "category_name", "description",
        "created_at", "updated_at"]),
    "products": ("product_id", [
        "product_id", "category_id", "sku", "product_name",
        "unit_price", "cost_price", "is_active",
        "created_at", "updated_at"]),
    "customers": ("customer_id", [
        "customer_id", "first_name", "last_name", "email", "phone",
        "signup_date", "is_active", "created_at", "updated_at"]),
    "addresses": ("address_id", [
        "address_id", "customer_id", "address_type", "address_line",
        "city", "state", "country", "postal_code", "is_default",
        "created_at", "updated_at"]),
}


def full_load(src, table):
    pk, cols = TABLES[table]
    col_list = ", ".join(cols)
    log.info("start full load: %s", table)

    cur = src.cursor()
    cur.execute(f"select {col_list} from shop.{table}")
    rows = cur.fetchall()
    cur.close()

    updates = ", ".join(f"{c} = excluded.{c}" for c in cols if c != pk)
    sql = (
        f"insert into staging.{table} ({col_list}) values %s "
        f"on conflict ({pk}) do update set {updates}, _loaded_at = now()"
    )
    with warehouse_conn() as wh:
        cur = wh.cursor()
        execute_values(cur, sql, rows)
        cur.close()

    log.info("done full load: %s, rows read=%d, rows loaded=%d",
             table, len(rows), len(rows))


if __name__ == "__main__":
    with source_conn() as src:
        for table in TABLES:
            try:
                full_load(src, table)
            except Exception:
                log.exception("FAILED full load: %s", table)