import os
from pathlib import Path

import pandas as pd
import plotly.express as px
import psycopg
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / "ex00" / ".env")

df = pd.DataFrame()
with psycopg.connect(
    dbname=os.environ["POSTGRES_DB"],
    user=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host="localhost",
    port=5432,
) as conn:
    with conn.cursor() as cur:
        cur.execute(
            """SELECT event_type, COUNT(*)
                FROM customers
                GROUP BY event_type;"""
        )
        result = cur.fetchall()
        df = pd.DataFrame(result, columns=["event", "count"])
        fig = px.pie(df, values="count", names="event")
        fig.show()
