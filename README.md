# eticaret_demo - E-Ticaret Stok ve Marj Paneli

**Ogrenci:** Arda AKKUS - 265815038  
**Program:** Yapay Zeka Operatorlugu (1. Sinif)  
**Ders:** Programlama 1 (2026-2027 Guz)  
**Marka / Sunum Basligi:** izciSAN

## Proje Ozeti
CSV tabanli e-ticaret urunlerinin alis/satis fiyatlari, kar marji, stok durumu ve kritik stok esikleri konsol uzerinden yonetilir.

## Klasor Yapisi
- `main.py`: Ana giris noktasi ve `while` dongulu konsol menusu.
- `src/modeller.py`: `Urun` sinifi ve marj/stok hesaplamalari.
- `src/veri_islemleri.py`: `csv` ve `try/except` ile okuma/kaydetme.
- `src/analiz.py`: Kritik stok, dusuk marj, ozet metrik ve satis islemleri.
- `src/arayuz.py`: Tablo formatlama ve hatasiz sayi alma.
- `data/urunler.csv`: Ornek urun verisi.
- `docs/`: PDF rapor (en fazla 5 sayfa), sunum dosyalari ve diyagramlar.

## Calistirma
```cmd
python main.py
```
