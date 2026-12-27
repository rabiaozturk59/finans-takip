"""Kişisel Finans Takip - Streamlit uygulaması (Sürüm 0.1)

Çalıştırma:  streamlit run app.py
"""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
from ingest import ekstre_temizle

GERCEK_VERI = Path("data/expenses.csv")                   # senin verin (GitHub'a gitmez)
ORNEK_VERI = Path("data/sample/expenses_sample.csv")      # sahte örnek veri
TEMIZ_VERI = Path("data/clean/gider_temiz.csv")
KATEGORILER = ["Market", "Ulaşım", "Yeme-İçme", "Fatura", "Eğlence", "Giyim", "Sağlık", "Diğer"]

st.set_page_config(page_title="Finans Takip", page_icon="💰", layout="wide")


@st.cache_data
def veri_yukle(yol: str, degisim_zamani: float) -> pd.DataFrame:
    df = pd.read_csv(yol, parse_dates=["tarih"])
    df["ay"] = df["tarih"].dt.to_period("M").astype(str)
    return df


def kaynak_sec() -> Path:
    if GERCEK_VERI.exists():
        return GERCEK_VERI
    if TEMIZ_VERI.exists():
        return TEMIZ_VERI
    return ORNEK_VERI


def harcama_ekle(tarih, kategori, tutar, not_):
    yeni = pd.DataFrame([{"tarih": tarih, "kategori": kategori, "tutar": tutar, "not": not_}])
    if GERCEK_VERI.exists():
        yeni.to_csv(GERCEK_VERI, mode="a", header=False, index=False)
    else:
        # ilk harcamada örnek veriyi değil, boş bir dosyayı başlat
        yeni.to_csv(GERCEK_VERI, index=False)


# ---------------- Kenar çubuğu: harcama ekleme ----------------
st.sidebar.header("➕ Harcama Ekle")
with st.sidebar.form("harcama_formu", clear_on_submit=True):
    tarih = st.date_input("Tarih")
    kategori = st.selectbox("Kategori", KATEGORILER)
    tutar = st.number_input("Tutar (TL)", min_value=0.0, step=10.0)
    not_ = st.text_input("Not (isteğe bağlı)")
    if st.form_submit_button("Kaydet") and tutar > 0:
        harcama_ekle(tarih, kategori, tutar, not_)
        st.cache_data.clear()
        st.sidebar.success("Kaydedildi!")

st.sidebar.header("🎯 Aylık Bütçe Limitleri")
limitler = {k: st.sidebar.number_input(f"{k} (TL)", min_value=0, value=3000, step=250)
            for k in KATEGORILER}

# ---------------- Ana sayfa ----------------
kaynak = kaynak_sec()
st.title("💰 Kişisel Finans Takip")
if kaynak == ORNEK_VERI:
    st.info("Şu an **sahte örnek veri** gösteriliyor. Soldan harcama ekleyince kendi verin başlar.")

df = veri_yukle(str(kaynak), kaynak.stat().st_mtime)

aylar = sorted(df["ay"].unique())
secili_ay = st.selectbox("Ay seç", aylar, index=len(aylar) - 1)
ay_df = df[df["ay"] == secili_ay]

# Özet kutuları
toplam = ay_df["tutar"].sum()
onceki = aylar[aylar.index(secili_ay) - 1] if aylar.index(secili_ay) > 0 else None
fark = None
if onceki:
    onceki_toplam = df[df["ay"] == onceki]["tutar"].sum()
    fark = toplam - onceki_toplam

c1, c2, c3 = st.columns(3)
c1.metric("Bu ayki toplam harcama", f"{toplam:,.0f} TL",
          f"{fark:+,.0f} TL (önceki aya göre)" if fark is not None else None,
          delta_color="inverse")
c2.metric("İşlem sayısı", len(ay_df))
c3.metric("Ortalama işlem", f"{ay_df['tutar'].mean():,.0f} TL")

# Bütçe uyarıları
st.subheader("Bütçe Durumu")
kat_toplam = ay_df.groupby("kategori")["tutar"].sum()
en_cok = kat_toplam.idxmax()
st.info(f"Bu ay en çok harcama: {en_cok} ({kat_toplam.max():,.0f} TL)")
for kat, harcanan in kat_toplam.items():
    limit = limitler.get(kat, 0)
    if limit > 0:
        oran = harcanan / limit
        if oran > 1:
            st.error(f"⚠️ {kat}: {harcanan:,.0f} / {limit:,.0f} TL  (limit aşıldı!)")
        elif oran > 0.8:
            st.warning(f"{kat}: {harcanan:,.0f} / {limit:,.0f} TL  (limite yaklaşıyor)")
        else:
            st.progress(min(oran, 1.0), text=f"{kat}: {harcanan:,.0f} / {limit:,.0f} TL")

# Grafikler
g1, g2 = st.columns(2)
with g1:
    st.plotly_chart(px.pie(kat_toplam.reset_index(), names="kategori", values="tutar",
                           title="Kategorilere göre dağılım"), use_container_width=True)
with g2:
    aylik = df.groupby("ay")["tutar"].sum().reset_index()
    st.plotly_chart(px.line(aylik, x="ay", y="tutar", markers=True,
                            title="Aylık toplam harcama"), use_container_width=True)

with st.expander("Bu ayın harcama listesi"):
    st.dataframe(ay_df.drop(columns="ay").sort_values("tarih", ascending=False),
                 use_container_width=True)
st.subheader("📈 Gelecek ay tahmini")
aylik_toplam = df.groupby("ay")["tutar"].sum()
if len(aylik_toplam) < 6:
    st.info("Tahmin için en az 6 aylık veri gerekiyor.")
else:
    st.metric("Gelecek ay tahmini (son 3 ay ortalaması)", f"{aylik_toplam.tail(3).mean():,.0f} TL")
st.subheader("🚨 Olağandışı harcamalar")
esik = st.slider("Hassasiyet (z eşiği)", 1.0, 3.0, 2.0, 0.1)
grup = df.groupby("kategori")["tutar"]
df["z"] = (df["tutar"] - grup.transform("mean")) / grup.transform("std")
anormal = df[df["z"] > esik]
if anormal.empty:
    st.success("Bu eşikte olağandışı harcama yok.")
else:
    st.dataframe(anormal[["tarih", "kategori", "tutar", "z"]].round(2))
st.divider()
st.header("📄 Banka ekstresi yükle")
yuklenen = st.file_uploader("Ekstre dosyası seç (CSV)", type="csv")
if yuklenen is not None:
    temiz = ekstre_temizle(yuklenen)
    st.success(f"{len(temiz)} harcama okundu")
    st.dataframe(temiz)
