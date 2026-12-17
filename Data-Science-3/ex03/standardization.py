import pandas as pd
import plotly.graph_objects as go
from sklearn.preprocessing import StandardScaler

for name in (r"/home/adylewsk/Downloads/Train_knight.csv", r"/home/adylewsk/Downloads/Test_knight.csv"):
df_train = pd.read_csv(r"/home/adylewsk/Downloads/Train_knight.csv")
print(df_train)
std = StandardScaler().fit_transform(df_train.drop(columns="knight"))
df_train_std = pd.DataFrame(
    std, columns=df_train.drop(columns="knight").columns
)
df_train_std["knight"] = df_train["knight"]
print(df_train_std)

df_test = pd.read_csv(r"/home/adylewsk/Downloads/Test_knight.csv")
print(df_test)
std = StandardScaler().fit_transform(df_test)
df_test_std = pd.DataFrame(std, columns=df_test.columns)
print(df_test_std)

for x, y in (("Empowered", "Prescience"), ("Midi-chlorien", "Push")):
    fig = go.Figure()
    for k, col in zip(df_train_std["knight"].unique(), ("blue", "red")):
        df = df_train_std[df_train_std["knight"] == k]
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
            x=df_test_std[x],
            y=df_test_std[y],
            opacity=0.6,
            mode="markers",
            name="Knight",
            marker=dict(color="green", size=18),
        )
    )
    fig.show()
