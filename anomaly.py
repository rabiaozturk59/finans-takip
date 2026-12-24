import pandas as pd

df = pd.read_csv("data/clean/gider_temiz.csv")
ozet = df.groupby("kategori")["tutar"].agg(["mean", "std"])
print(ozet.round(2))
grup = df.groupby("kategori")["tutar"]
df["z"] = (df["tutar"] - grup.transform("mean")) / grup.transform("std")
print(df.sort_values("z", ascending=False).head(5)[["tarih", "aciklama", "tutar", "kategori", "z"]].round(2))
ESIK = 1.5
anormal = df[df["z"] > ESIK]
print(f"\nEsik {ESIK}: {len(anormal)} anormal harcama")
print(anormal[["tarih", "aciklama", "tutar", "kategori"]])