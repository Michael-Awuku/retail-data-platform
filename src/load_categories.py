from psycopg2.extras import execute_values

from db import source_conn, warehouse_conn


def load_categories():
    # 1. Extract: read from the source (read-only)
    with source_conn() as src:
        cur = src.cursor()
        cur.execute(
            "select category_id, category_name, description, created_at, updated_at "
            "from shop.categories"
        )
        rows = cur.fetchall()
        cur.close()

    # 2. Load: write to staging in the warehouse
    with warehouse_conn() as wh:
        cur = wh.cursor()
        execute_values(
            cur,
            """
            insert into staging.categories
                (category_id, category_name, description, created_at, updated_at)
            values %s
            on conflict (category_id) do update set
                category_name = excluded.category_name,
                description   = excluded.description,
                created_at    = excluded.created_at,
                updated_at    = excluded.updated_at,
                _loaded_at    = now()
            """,
            rows,
        )
        cur.close()

    print(f"loaded {len(rows)} rows into staging.categories")


if __name__ == "__main__":
    load_categories()