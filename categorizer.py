import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

df = pd.read_csv("data/clean/gider_temiz.csv")

ek = pd.DataFrame({
    "aciklama": ["KAHVE DUNYASI", "CAFE NERO", "BURGER KING", "SIMIT SARAYI", "DOMINOS PIZZA",
                 "METRO ISTANBUL", "MARMARAY BILET", "IETT METROBUS", "TAKSI DURAGI"],
    "kategori": ["Yeme-İçme", "Yeme-İçme", "Yeme-İçme", "Yeme-İçme", "Yeme-İçme",
                 "Ulaşım", "Ulaşım", "Ulaşım", "Ulaşım"],
})
egitim = pd.concat([df[["aciklama", "kategori"]], ek], ignore_index=True)

X_egitim, X_test, y_egitim, y_test = train_test_split(
    egitim["aciklama"], egitim["kategori"], test_size=0.3, random_state=42
)

model = make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000))
model.fit(X_egitim, y_egitim)

tahmin = model.predict(X_test)
print("Dogruluk:", accuracy_score(y_test, tahmin))
print(pd.DataFrame({"aciklama": X_test, "gercek": y_test, "tahmin": tahmin}))
