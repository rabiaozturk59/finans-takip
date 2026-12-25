import pandas as pd

df = pd.read_csv("data/sample/expenses_sample.csv", parse_dates=["tarih"])
aylik = df.groupby(df["tarih"].dt.to_period("M"))["tutar"].sum()
print(aylik.round(0))
son3 = aylik.tail(3).mean()
print("Son 3 ay ortalamasi:", round(son3))
import numpy as np

x = np.arange(len(aylik))
egim, kesisim = np.polyfit(x, aylik.values, 1)
dogru_tahmin = egim * len(aylik) + kesisim
print("Dogru tahmini:", round(dogru_tahmin), "| aylik egim:", round(egim))
egitim = aylik.iloc[:-3]
test = aylik.iloc[-3:]

taban = egitim.tail(3).mean()
e, k = np.polyfit(np.arange(len(egitim)), egitim.values, 1)
dogru = e * np.arange(len(egitim), len(aylik)) + k

print("Taban hata:", round((test - taban).abs().mean()))
print("Dogru hata:", round(np.abs(test.values - dogru).mean()))