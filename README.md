\# 💰 Kişisel Finans Takip



Banka ekstresini temizleyen, harcamaları kategorilere ayıran, olağandışı harcamaları ve gelecek ay harcamasını analiz eden bir Streamlit uygulaması. Python (pandas, scikit-learn, Streamlit) ile geliştirildi.



> \\\*\\\*Not:\\\*\\\* Projedeki tüm veri sentetik (sahte) örnek veridir, kişisel veri içermez. Sonuçlar yöntemi göstermek içindir, gerçek bir başarı iddiası değildir.



!\[Uygulama ekran görüntüsü](docs/Ekran.png)



\## Özellikler

\- Harcama ekleme, aylık özet, önceki aya göre değişim

\- Kategori bazlı bütçe limiti uyarıları, kategori dağılımı ve aylık trend grafikleri

\- \*\*Banka ekstresi yükleme:\*\* dağınık CSV dosyasını okur ve temizler (noktalı virgül ayracı, `1.250,50` biçimli tutarlar, banka toplam satırı, gelir/gider ayrımı)

\- \*\*Otomatik kategori:\*\* önce anahtar kelime kuralları, kuralın bilmediği harcamalar için TF-IDF + lojistik regresyon modeli

\- \*\*Olağandışı harcama tespiti:\*\* kategori bazlı z-skoru, eşik kaydırıcıyla ayarlanır

\- \*\*Gelecek ay tahmini:\*\* son 3 ayın ortalaması (6 aydan az veri varsa tahmin göstermez)



\## Yöntemler ve sonuçlar

\- \*\*Kategori modeli:\*\* veri %70 eğitim, %30 test olarak bölündü. Doğruluk 0,81 (16 test örneği, yani küçük veri). Hatalar incelendi: az örnekli kategoriler ve `KADIKOY` gibi kelimelerin yanlış kategoriyle birlikte görülmesi modeli yanılttı.

\- \*\*Tahmin yöntemi seçimi:\*\* 18 aylık örnek veride son 3 ay test için ayrıldı. Son 3 ay ortalaması (ortalama hata 3.504 TL), doğrusal eğilimi (4.492 TL) geçti, bu yüzden basit yöntem seçildi.

\- \*\*Yıl sonu simülasyonu (`monte\\\_carlo.py`):\*\* aylık toplamlardan 10.000 kez yeniden örnekleme (bootstrap). Yıllık harcamanın %5-%95 aralığı yaklaşık 195 bin - 234 bin TL. Varsayımlar: aylar birbirinden bağımsız, enflasyon ve mevsimsellik yok sayıldı.



\## Dosyalar

\- `app.py`: Streamlit arayüzü

\- `ingest.py`: ekstre temizleme ve kategori verme

\- `categorizer.py`: kategori modelini değerlendirme betiği

\- `anomaly.py`, `forecast.py`, `monte\\\_carlo.py`: analiz betikleri

\- `generate\\\_sample\\\_data.py`: sahte örnek veri üretir



\## Kurulum

```bash

pip install -r requirements.txt

python generate\\\_sample\\\_data.py

streamlit run app.py

```

Ekstre temizleme için kendi CSV dosyanızı `data/raw/` klasörüne koyun (bu klasör Git'e dahil değildir).



\## Yol haritası

\- \[x] Banka ekstresi içe aktarma

\- \[x] Kural + model ile kategori tahmini

\- \[x] Olağandışı harcama tespiti

\- \[x] Gelecek ay tahmini

\- \[x] Yıl sonu simülasyonu

\- \[ ] Ekran görüntüsü

\- \[ ] Testler

\- \[ ] Gerçek ekstre ile deneme

\- \[ ] Canlı yayın

