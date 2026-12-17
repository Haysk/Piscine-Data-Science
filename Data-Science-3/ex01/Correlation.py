# %%
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

df_train = pd.read_csv(Path(r"/home/adylewsk/Downloads/Train_knight.csv"))
df_train["knight"] = df_train["knight"] == "Jedi"
cor = df_train.corr().abs()
print(cor["knight"].sort_values(ascending=False))
