"""E-ticaret Stok ve Marj Paneli - Ana giris noktasi."""

from pathlib import Path
from src.modeller import Urun
from src.veri_islemleri import urunleri_yukle, urunleri_kaydet
from src.analiz import (
    kritik_urunleri_bul,
    dusuk_marjli_urunleri_bul,
    ozet_metrikleri_hesapla,
    satis_isle,
)
from src.arayuz import (
    menu_yazdir,
    urun_tablosu_yazdir,
    ozet_yazdir,
    pozitif_sayi_al,
)

VERI_DOSYASI = Path("data") / "urunler.csv"


def yeni_urun_ekle(urunler):
    """Kullanicidan aldigi bilgilerle yeni Urun nesnesi ekler."""
    urun_id = input("Urun ID (orn. U005): ").strip().upper()
    ad = input("Urun adi: ").strip()
    if not urun_id or not ad:
        print("ID ve urun adi bos birakilamaz.")
        return

    for mevcut in urunler:
        if mevcut.urun_id == urun_id:
            print("Bu Urun ID zaten kayitli.")
            return

    alis = pozitif_sayi_al("Alis fiyati (TL): ", tam_sayi=False)
    satis = pozitif_sayi_al("Satis fiyati (TL): ", tam_sayi=False)
    stok = pozitif_sayi_al("Baslangic stogu (adet): ", tam_sayi=True)
    kritik = pozitif_sayi_al("Kritik stok esigi (adet): ", tam_sayi=True)

    yeni = Urun(urun_id, ad, alis, satis, stok, kritik)
    urunler.append(yeni)
    print("Urun listeye eklendi.")


def rapor_3_yazdir(urunler):
    """Kritik stok ve dusuk marjli urunleri ekrana basar."""
    kritik = kritik_urunleri_bul(urunler)
    dusuk_marj = dusuk_marjli_urunleri_bul(urunler)
    print("\n--- Kritik / Tukenen Urunler ---")
    urun_tablosu_yazdir(kritik)
    print("\n--- Dusuk Marjli Urunler (^< %%20) ---")
    urun_tablosu_yazdir(dusuk_marj)


def main():
    """Programin ana calisma dongusu."""
    urunler = urunleri_yukle(VERI_DOSYASI)
    while True:
        menu_yazdir()
        secim = input("Seciminiz: ").strip()

        if secim == "1":
            urun_tablosu_yazdir(urunler)
        elif secim == "2":
            ozet_yazdir(ozet_metrikleri_hesapla(urunler))
        elif secim == "3":
            rapor_3_yazdir(urunler)
        elif secim == "4":
            yeni_urun_ekle(urunler)
            urunleri_kaydet(VERI_DOSYASI, urunler)
        elif secim == "5":
            urun_id = input("Satilacak Urun ID: ").strip()
            adet = pozitif_sayi_al("Satis adedi: ", tam_sayi=True)
            ok, mesaj, tutar = satis_isle(urunler, urun_id, adet)
            print(mesaj)
            if ok:
                print(f"Satis Tutari: {tutar:.2f} TL")
                urunleri_kaydet(VERI_DOSYASI, urunler)
        elif secim == "0":
            urunleri_kaydet(VERI_DOSYASI, urunler)
            print("Cikis yapildi.")
            break
        else:
            print("Gecersiz secim, tekrar deneyin.")


if __name__ == "__main__":
    main()
