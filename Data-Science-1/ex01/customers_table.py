import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from psycopg import sql

load_dotenv(Path(__file__).resolve().parents[1] / "ex00" / ".env")

with psycopg.connect(
    dbname=os.environ["POSTGRES_DB"],
    user=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host="localhost",
    port=5432,
) as conn:
    with conn.cursor() as cur:
        cur.execute("DROP TABLE IF EXISTS customers;")
        cur.execute(
            """SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'public';"""
        )
        fields = [
            sql.SQL(" SELECT * FROM {}").format(sql.Identifier(row[0]))
            for row in cur.fetchall()
            if row[0].startswith("data_20")
        ]
        union = sql.SQL(" UNION ALL").join(fields)

        table = sql.SQL("CREATE TABLE customers AS {};").format(union)
        cur.execute(table)
