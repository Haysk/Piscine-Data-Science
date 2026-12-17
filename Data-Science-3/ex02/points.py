import pandas as pd
import plotly.graph_objects as go

df_train = pd.read_csv(r"/home/adylewsk/Downloads/Train_knight.csv")
df_test = pd.read_csv(r"/home/adylewsk/Downloads/Test_knight.csv")
for x, y in (("Empowered", "Prescience"), ("Midi-chlorien", "Push")):
    fig = go.Figure()
    for k, col in zip(df_train["knight"].unique(), ("blue", "red")):
        df = df_train[df_train["knight"] == k]
        fig.add_trace(
            go.Scattergl(
                x=df[x],
                y=df[y],
                opacity=0.6,
                mode="markers",
                name=k,
                marker=dict(color=col, size=18),
            )
        )
    fig.show()

    fig = go.Figure()
    fig.add_trace(
        go.Scattergl(
            x=df_test[x],
            y=df_test[y],
            opacity=0.6,
            mode="markers",
            name="Knight",
            marker=dict(color="green", size=18),
        )
    )
    fig.show()
