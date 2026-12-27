import numpy as np
import pandas as pd

df = pd.read_csv("data/sample/expenses_sample.csv", parse_dates=["tarih"])
aylik = df.groupby(df["tarih"].dt.to_period("M"))["tutar"].sum().values

rng = np.random.default_rng(42)
N = 10000
yillik = rng.choice(aylik, size=(N, 12)).sum(axis=1)

MAAS = 28000
birikim = MAAS * 12 - yillik

print("Yillik harcama (%5, %50, %95):", np.percentile(yillik, [5, 50, 95]).round(0))
print("Birikim (%5, %50, %95):", np.percentile(birikim, [5, 50, 95]).round(0))