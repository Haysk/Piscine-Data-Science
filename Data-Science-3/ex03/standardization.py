from matplotlib.pyplot import title
import pandas as pd
import plotly.graph_objects as go
from sklearn.preprocessing import StandardScaler

COLORS = {"Knight": "green", "Jedi": "blue", "Sith": "red"}

for name, path in (
    ("train", r"/home/adylewsk/Downloads/Train_knight.csv"),
    ("test", r"/home/adylewsk/Downloads/Test_knight.csv"),
):
    df = pd.read_csv(path)
    print(df)
    tmp = df.drop(columns="knight", errors="ignore")
    std = StandardScaler().fit_transform(tmp)
    std = pd.DataFrame(std, columns=tmp.columns)
    std["knight"] = df.get("knight", "Knight")
    print(std)

    for x, y in (
        ("Empowered", "Prescience"),
        ("Midi-chlorien", "Push"),
    ):
        fig = go.Figure()
        for knight, data in std.groupby("knight"):
            fig.add_trace(
                go.Scattergl(
                    x=data[x],
                    y=data[y],
                    opacity=0.6,
                    mode="markers",
                    name=knight,
                    marker=dict(color=COLORS[str(knight)], size=18),
                    showlegend=True,
                )
            )
            fig.update_xaxes(title=x)
            fig.update_yaxes(title=y)
        fig.show()
