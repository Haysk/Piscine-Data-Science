import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

df_test = pd.read_csv(Path(r"/home/adylewsk/Downloads/Test_knight.csv"))

fig, axes = plt.subplots(6, 5, figsize=(9, 9))
for axe, name in zip(axes.flat, df_test.columns):
    axe.hist(df_test[name], label="Knight", bins=40, color="green", alpha=0.6)
    axe.set_title(name)
    axe.legend(fontsize="xx-small")
fig.tight_layout()
plt.show()

df_train = pd.read_csv(Path(r"/home/adylewsk/Downloads/Train_knight.csv"))
df_jedi = df_train[df_train["knight"] == "Jedi"]
df_sith = df_train[df_train["knight"] == "Sith"]
fig, axes = plt.subplots(6, 5, figsize=(9, 9))
for axe, name in zip(axes.flat, df_train.columns.drop("knight")):
    r = (df_train[name].min(), df_train[name].max())
    axe.hist(
        df_jedi[name],
        label="Jedi",
        bins=50,
        color="blue",
        alpha=0.6,
    )
    axe.hist(
        df_sith[name],
        label="Sith",
        bins=50,
        color="red",
        alpha=0.3,
    )
    axe.set_title(name)
    axe.legend(fontsize="xx-small")
fig.tight_layout()
plt.show()
