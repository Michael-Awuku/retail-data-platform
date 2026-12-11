from db import source_conn
from full_load import TABLES as FULL_TABLES, full_load
from incremental_load import TABLES as INCREMENTAL_TABLES, run_with_retry
from logger import get_logger

log = get_logger()


def main():
    log.info("pipeline started")
    with source_conn() as src:
        for table in FULL_TABLES:
            try:
                full_load(src, table)
            except Exception:
                log.exception("FAILED full load: %s", table)
    for table in INCREMENTAL_TABLES:
        run_with_retry(table)
    log.info("pipeline finished")


if __name__ == "__main__":
    main()
