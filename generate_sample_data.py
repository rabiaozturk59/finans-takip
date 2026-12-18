"""Sentetik (sahte) harcama verisi üretir.
GitHub'a gerçek verini koymamak için örnek veriyi bununla oluşturuyoruz.

Çalıştırma:  python generate_sample_data.py
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

# kategori: (ayda ortalama işlem sayısı, ortalama tutar TL, standart sapma)
KATEGORILER = {
    "Market":      (12, 450, 150),
    "Ulaşım":      (20, 60, 20),
    "Yeme-İçme":   (8, 250, 90),
    "Fatura":      (3, 900, 250),
    "Eğlence":     (4, 300, 150),
    "Giyim":       (2, 800, 300),
    "Sağlık":      (1, 400, 200),
}

satirlar = []
for ay in pd.period_range("2025-01", "2026-06", freq="M"):
    # basit bir enflasyon etkisi: her ay tutarlar yaklaşık %2.5 artsın
    ay_no = (ay - pd.Period("2025-01", freq="M")).n
    carpan = 1.025 ** ay_no
    gun_sayisi = ay.days_in_month

    for kategori, (adet, ort, std) in KATEGORILER.items():
        n = max(1, rng.poisson(adet))
        for _ in range(n):
            tutar = max(10, rng.normal(ort, std)) * carpan
            gun = int(rng.integers(1, gun_sayisi + 1))
            satirlar.append({
                "tarih": ay.to_timestamp() + pd.Timedelta(days=gun - 1),
                "kategori": kategori,
                "tutar": round(float(tutar), 2),
                "not": "",
            })

    # her ay maaş (gelir değil, bu sürümde sadece gider takip ediyoruz)

df = pd.DataFrame(satirlar).sort_values("tarih").reset_index(drop=True)
df.to_csv("data/sample/expenses_sample.csv", index=False)
print(f"{len(df)} satır üretildi -> data/sample/expenses_sample.csv")
