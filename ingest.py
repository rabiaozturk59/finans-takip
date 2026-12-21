from pathlib import Path
import pandas as pd

KURALLAR = {
    "MIGROS": "Market", "BIM": "Market", "CARREFOUR": "Market",
    "IETT": "Ulaşım", "BELBIM": "Ulaşım",
    "STARBUCKS": "Yeme-İçme", "YEMEKSEPETI": "Yeme-İçme",
    "NETFLIX": "Eğlence", "SPOTIFY": "Eğlence", "SINEMA": "Eğlence",
    "TURKCELL": "Fatura", "IGDAS": "Fatura",
    "ZARA": "Giyim", "ECZANE": "Sağlık",
}


def ekstre_temizle(dosya):
    df = pd.read_csv(dosya, sep=";", skiprows=3)
    df["Tutar"] = df["Tutar"].str.replace(".", "", regex=False).str.replace(",", ".", regex=False).astype(float)
    df = df[df["Tarih"] != "TOPLAM"]
    df["Tarih"] = pd.to_datetime(df["Tarih"], format="%d.%m.%Y")
    gider = df[df["Tutar"] < 0].copy()
    gider["Tutar"] = -gider["Tutar"]
    gider = gider.rename(columns={"Tarih": "tarih", "Aciklama": "aciklama", "Tutar": "tutar"})
    gider = gider.drop(columns=["Bakiye"])
    gider["kategori"] = "Diğer"
    for anahtar, kat in KURALLAR.items():
        gider.loc[gider["aciklama"].str.contains(anahtar), "kategori"] = kat
    return gider


if __name__ == "__main__":
    gider = ekstre_temizle("data/raw/ekstre_sahte.csv")
    print(gider["kategori"].value_counts())
    Path("data/clean").mkdir(parents=True, exist_ok=True)
    gider.to_csv("data/clean/gider_temiz.csv", index=False)
    print("Kaydedildi")