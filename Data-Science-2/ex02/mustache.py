import os
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import psycopg
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / "ex00" / ".env")

pd.options.display.float_format = "{:.6f}".format
with psycopg.connect(
    dbname=os.environ["POSTGRES_DB"],
    user=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host="localhost",
    port=5432,
) as conn:
    df = pd.read_sql(
        """
        SELECT price
        FROM customers
        WHERE event_type = 'purchase'
        """,
        conn,
    )
    print(df["price"].describe())

    fig = go.Figure()
    fig.add_trace(go.Box(x=df["price"], name=""))
    fig.update_xaxes(title="price")
    fig.show()
    fig.update_traces(marker_opacity=0)
    fig.update_xaxes(range=[-0.5, 13], dtick=2)
    fig.show()
    df = pd.read_sql(
        """
        SELECT SUM(price) / COUNT(DISTINCT user_session) as value
        FROM customers
        WHERE event_type = 'purchase'
        GROUP BY user_id;
        """,
        conn,
    )
    fig = go.Figure()
    fig.add_trace(go.Box(x=df["value"], name=""))
    fig.show()
