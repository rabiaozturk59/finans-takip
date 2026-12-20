import pandas as pd
df = pd.read_csv("data/raw/ekstre_sahte.csv", sep=";", skiprows=3)
# Tutar: yaziyi sayiya cevir
df["Tutar"] = df["Tutar"].str.replace(".", "", regex=False).str.replace(",", ".", regex=False).astype(float)
# TOPLAM satirini at
df = df[df["Tarih"] != "TOPLAM"]
# Tarihi gercek tarihe cevir
df["Tarih"] = pd.to_datetime(df["Tarih"], format="%d.%m.%Y")
# Sadece giderler, isareti cevir
gider = df[df["Tutar"] < 0].copy()
gider["Tutar"] = -gider["Tutar"]
# Sutun adlari, Bakiye'yi at, gecici kategori
gider = gider.rename(columns={"Tarih": "tarih", "Aciklama": "aciklama", "Tutar": "tutar"})
gider = gider.drop(columns=["Bakiye"])
gider["kategori"] = "Diğer"
kurallar = {
    "MIGROS": "Market", "BIM": "Market", "CARREFOUR": "Market",
    "IETT": "Ulaşım", "BELBIM": "Ulaşım",
    "STARBUCKS": "Yeme-İçme", "YEMEKSEPETI": "Yeme-İçme",
    "NETFLIX": "Eğlence", "SPOTIFY": "Eğlence", "SINEMA": "Eğlence",
    "TURKCELL": "Fatura", "IGDAS": "Fatura",
    "ZARA": "Giyim", "ECZANE": "Sağlık",
}
for anahtar, kat in kurallar.items():
    gider.loc[gider["aciklama"].str.contains(anahtar), "kategori"] = kat
print(gider["kategori"].value_counts())
print(gider.head())
from pathlib import Path
Path("data/clean").mkdir(parents=True, exist_ok=True)
gider.to_csv("data/clean/gider_temiz.csv", index=False)
print("Kaydedildi")