from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

KURALLAR = {
    "MIGROS": "Market", "BIM": "Market", "CARREFOUR": "Market",
    "IETT": "Ulaşım", "BELBIM": "Ulaşım",
    "STARBUCKS": "Yeme-İçme", "YEMEKSEPETI": "Yeme-İçme",
    "NETFLIX": "Eğlence", "SPOTIFY": "Eğlence", "SINEMA": "Eğlence",
    "TURKCELL": "Fatura", "IGDAS": "Fatura",
    "ZARA": "Giyim", "ECZANE": "Sağlık",
}

EK_ORNEKLER = pd.DataFrame({
    "aciklama": ["KAHVE DUNYASI", "CAFE NERO", "BURGER KING", "SIMIT SARAYI", "DOMINOS PIZZA",
                 "METRO ISTANBUL", "MARMARAY BILET", "IETT METROBUS", "TAKSI DURAGI"],
    "kategori": ["Yeme-İçme", "Yeme-İçme", "Yeme-İçme", "Yeme-İçme", "Yeme-İçme",
                 "Ulaşım", "Ulaşım", "Ulaşım", "Ulaşım"],
})


def model_ile_tahmin(gider):
    bos = gider["kategori"] == "Diğer"
    if not bos.any():
        return gider
    egitim = pd.concat([gider.loc[~bos, ["aciklama", "kategori"]], EK_ORNEKLER], ignore_index=True)
    model = make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000))
    model.fit(egitim["aciklama"], egitim["kategori"])
    gider.loc[bos, "kategori"] = model.predict(gider.loc[bos, "aciklama"])
    return gider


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
    gider = model_ile_tahmin(gider)
    return gider


if __name__ == "__main__":
    gider = ekstre_temizle("data/raw/ekstre_sahte.csv")
    print(gider["kategori"].value_counts())
    Path("data/clean").mkdir(parents=True, exist_ok=True)
    gider.to_csv("data/clean/gider_temiz.csv", index=False)
    print("Kaydedildi")