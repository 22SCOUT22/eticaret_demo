# izciSAN — eticaret_demo (E-Ticaret Stok ve Marj Paneli)

Programlama 1 (2026–2027 Güz) dönem sonu projesi kapsamında geliştirilen, CSV tabanlı e-ticaret stok, kritik eşik, kâr marjı ve satış takip uygulamasıdır. Modüler Python mimarisiyle tek giriş noktası (`main.py`) üzerinden çalışır ve toplam kaynak kodu 1000 satır sınırının altında tutulur[cite: 1, 10, 11].

## Kimlik ve Depo Bilgileri
* **Öğrenci:** Arda AKKUŞ
* **Öğrenci No:** 265815038
* **Program / Sınıf:** Yapay Zekâ Operatörlüğü (1. Sınıf) — Tosya MYO
* **Öğretim Elemanı:** Öğr. Gör. Halil İbrahim BAYAT
* **GitHub Deposu:** https://github.com/22SCOUT22/eticaret_demo
* **Sunum / Marka Başlığı:** izciSAN

## Problem, Çözüm ve Kapsam
* **Problem:** Küçük ölçekli e-ticaret operasyonlarında alış/satış fiyatı, kâr marjı ve stok kritik eşiklerinin elle takibi fiyatlama hatalarına ve stok tükenmesine yol açar[cite: 1, 10].
* **Çözüm:** `data/urunler.csv` kayıtları `Urun` nesnelerine dönüştürülür; birim kâr, kâr marjı yüzdesi, kritik/tükendi stok durumu, özet metrikler ve kalıcı satış kayıtları üretilir.
* **Kapsam:** Ürün listeleme, özet metrik raporu, kritik stok ve düşük marj (< %20) analizi, yeni ürün ekleme ve stok düşümlü satış kaydı.
* **Hata Yönetimi:** Hatalı sayısal girişler ve dosya okuma/yazma istisnaları `while` döngüleri ve `try/except` bloklarıyla program çökmeden yakalanır.

## Klasör Yapısı
```text
eticaret_demo/
├── main.py                              # Tek giriş noktası ve ana menü döngüsü
├── requirements.txt                     # Bağımlılık açıklaması (standart kütüphane)
├── .gitignore                           # Git dışlama kuralları
├── README.md                            # Proje dokümantasyonu
├── data/
│   └── urunler.csv                      # Örnek stok ve fiyat veri seti
├── docs/
│   ├── eticaret_demo_proje_raporu.pdf   # En fazla 5 sayfalık proje raporu
│   └── eticaret_demo_sunum.pdf          # 10–15 dakikalık sunum dosyası
└── src/
    ├── __init__.py                        # Paket tanımı
    ├── modeller.py                      # Urun sınıfı ve marj/stok metodları
    ├── veri_islemleri.py                # CSV okuma/yazma ve try/except kontrolü
    ├── analiz.py                        # Kritik stok, düşük marj, özet ve satış
    └── arayuz.py                        # Konsol menüsü, tablo ve sayı doğrulama
