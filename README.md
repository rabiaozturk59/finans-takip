# 💰 Kişisel Finans Takip

Harcamaları kaydeden, bütçe limitlerini izleyen ve (ilerleyen sürümlerde) veri bilimi
yöntemleriyle analiz eden bir Streamlit uygulaması.

## Özellikler (v0.1)
- Harcama ekleme (tarih, kategori, tutar, not)
- Aylık özet ve önceki aya göre değişim
- Kategori bazlı bütçe limiti uyarıları
- Kategori dağılımı ve aylık trend grafikleri

## Yol haritası
- [ ] Banka ekstresi (CSV/Excel) içe aktarma
- [ ] Açıklamadan otomatik kategori tahmini (TF-IDF + Logistic Regression)
- [ ] Anomali tespiti (Isolation Forest)
- [ ] Gelecek ay harcama tahmini (ARIMA / baseline karşılaştırması)
- [ ] Monte Carlo ile yıl sonu birikim simülasyonu
- [ ] TÜFE ile enflasyon düzeltmesi (TCMB EVDS)

## Kurulum
```bash
pip install -r requirements.txt
python generate_sample_data.py   # sahte örnek veri üretir
streamlit run app.py
```

> Not: Gerçek harcama verin `data/expenses.csv` dosyasında tutulur ve `.gitignore` sayesinde GitHub'a gitmez.
