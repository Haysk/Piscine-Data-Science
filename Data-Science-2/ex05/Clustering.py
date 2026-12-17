import os
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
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
    X = df.set_index("user_id")
    pipe = make_pipeline(
        StandardScaler(),
        KMeans(
            n_clusters=6,
            n_init=10,
            random_state=42,
        ),
    )
    X["groupe"] = pipe.fit_predict(X)
    centers = pipe["standardscaler"].inverse_transform(
        pipe["kmeans"].cluster_centers_
    )
    groupe = X.groupby("groupe").mean()
    big = groupe.sort_values("freq", ascending=False)
    other = big[3:].sort_values("recent", ascending=False)
    keys = [*big[:3].index, *other.index]
    X["groupe"] = X["groupe"].map(
        dict(
            zip(
                keys,
                ["Platine", "Gold", "Silver", "Inactive", "To Revive", "New"],
            )
        )
    )

    nb = X["groupe"].value_counts(ascending=True)
    fig = go.Figure(
        go.Bar(
            x=nb.values,
            y=nb.index,
            orientation="h",
            text=nb.values,
            textposition="outside",
        )
    )
    fig.update_yaxes(title="number of customers")
    fig.show()
    fig = go.Figure()
    for nom, g in X.groupby("groupe"):
        fig.add_trace(
            go.Scattergl(
                x=g["recent"],
                y=g["freq"],
                name=nom,
                mode="markers",
            )
        )
    fig.add_trace(
        go.Scattergl(
            x=centers[:, 1],
            y=centers[:, 0],
            name="Centroide",
            mode="markers",
            marker=dict(size=18, color="yellow"),
        )
    )
    fig.update_xaxes(title="recency")
    fig.update_yaxes(type="log", title="frequency")
    fig.show()
