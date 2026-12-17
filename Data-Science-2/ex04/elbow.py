import os
from pathlib import Path

import pandas as pd
import plotly.express as px
import psycopg
from dotenv import load_dotenv
from sklearn.cluster import KMeans
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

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
    SELECT
        user_id,
        COUNT(*) AS freq,
        (SELECT MAX(event_time)::date
            from customers) - MAX(event_time)::date AS recent
            FROM customers
            WHERE event_type = 'purchase'
            GROUP BY user_id
    """,
        conn,
    )
    values = []
    X = df.set_index("user_id")
    x_range = range(1, 11)
    for i in x_range:
        pipe = make_pipeline(
            StandardScaler(), KMeans(n_clusters=i, n_init=10, random_state=42)
        )
        pipe.fit(X)
        values.append(pipe["kmeans"].inertia_)
    fig = px.line(
        x=x_range,
        y=values,
    )
    fig.update_layout(
        title="The Elbow Method",
        title_x=0.5,
    )
    fig.update_yaxes(title="", tickformat="d")
    fig.update_xaxes(title="Number of clusters")
    fig.show()
