import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

df = pd.read_csv("data/clean/gider_temiz.csv")

ek = pd.DataFrame({
    "aciklama": ["KAHVE DUNYASI", "CAFE NERO", "BURGER KING", "SIMIT SARAYI", "DOMINOS PIZZA",
                 "METRO ISTANBUL", "MARMARAY BILET", "IETT METROBUS", "TAKSI DURAGI"],
    "kategori": ["Yeme-İçme", "Yeme-İçme", "Yeme-İçme", "Yeme-İçme", "Yeme-İçme",
                 "Ulaşım", "Ulaşım", "Ulaşım", "Ulaşım"],
})
egitim = pd.concat([df[["aciklama", "kategori"]], ek])

model = make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000))
model.fit(egitim["aciklama"], egitim["kategori"])

yeni = ["MIGROS ANKARA", "IETT AKTARMA", "KAHVE DUNYASI", "STARBUCKS KADIKOY"]
print(model.predict(yeni))