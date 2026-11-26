import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()
conn = psycopg2.connect(
    host = os.getenv("WAREHOUSE_DB_HOST"),
    port = os.getenv("WAREHOUSE_DB_PORT"),
    dbname = os.getenv("WAREHOUSE_DB_NAME"),
    user = os.getenv("WAREHOUSE_DB_USER"),
    password = os.getenv("WAREHOUSE_DB_PASSWORD"),
    connect_timeout = 10,
)
cur = conn.cursor()
cur.execute("Select current_database();")
print("connected to: ", cur.fetchone()[0])
cur.close()
conn.close()