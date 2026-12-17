import os
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import psycopg
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / "ex00" / ".env")

with psycopg.connect(
    dbname=os.environ["POSTGRES_DB"],
    user=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host="localhost",
    port=5432,
) as conn:
    df = pd.read_sql(
        """
    SELECT user_id, COUNT(*) AS frequency, SUM(price) AS price
        FROM customers
        WHERE event_type = 'purchase'
        GROUP BY user_id
    """,
        conn,
    )
    fig = go.Figure()
    fig.add_trace(
        go.Histogram(x=df["frequency"], xbins=dict(start=0, end=40, size=8))
    )
    fig.update_layout(bargap=0.02)
    fig.update_xaxes(title="frequency")
    fig.update_yaxes(title="customers", tickformat="d")
    fig.show()
    fig = go.Figure()
    fig.add_trace(
        go.Histogram(x=df["price"], xbins=dict(start=-25, end=225, size=50))
    )
    fig.update_layout(bargap=0.02)
    fig.update_xaxes(title="monetary value in ₳")
    fig.update_yaxes(title="customers", tickformat="d")
    fig.show()
