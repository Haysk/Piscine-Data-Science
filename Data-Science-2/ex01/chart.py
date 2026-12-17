import os
from pathlib import Path

import pandas as pd
import plotly.express as px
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
        """SELECT
                DATE(event_time) as date,
                COUNT(DISTINCT user_id) AS customers_nbr,
                SUM(price) AS price,
                SUM(price) / COUNT(DISTINCT user_id) AS average
                    FROM customers
                    WHERE event_type = 'purchase'
                    GROUP BY date
                    ORDER BY date;""",
        conn,
    )
    fig = px.line(
        df,
        x="date",
        y="customers_nbr",
        labels={"customers_nbr": "Number of customers"},
    )
    fig.update_xaxes(dtick="M1")
    fig.show()
    df_month = pd.read_sql(
        """SELECT
                date_trunc('month', event_time)::date AS month,
                SUM(price) AS price
                    FROM customers
                    WHERE event_type = 'purchase'
                    GROUP BY month
                    ORDER BY month;""",
        conn,
    )
    fig = px.bar(
        df_month,
        x="month",
        y=df_month["price"].astype(float) / 1e6,
        labels={"y": "total sales in million of ₳"},
    )
    fig.show()
    fig = px.area(
        df,
        x="date",
        y=df["average"],
        labels={"y": "average spend/customers in ₳"},
    )
    fig.update_xaxes(dtick="M1")
    fig.update_yaxes(dtick=5)
    fig.show()
