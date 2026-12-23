"""Konsol arayuzu ve kullanici etkilesim fonksiyonlari."""


def menu_yazdir():
    """Ana menuyu ekrana yazdirir."""
    print("\n=== izciSAN - E-Ticaret Stok ve Marj Paneli ===")
    print("1 - Urunleri listele")
    print("2 - Ozet metrikleri goster")
    print("3 - Kritik ve dusuk marjli urunleri goster")
    print("4 - Yeni urun ekle")
    print("5 - Satis isle ve kaydet")
    print("0 - Cikis")


def urun_tablosu_yazdir(urunler):
    """Urun listesini okunakli tablo halinde yazdirir."""
    if not urunler:
        print("Kayitli urun bulunamadi.")
        return

    print("-" * 78)
    print(f"{'ID':<6} {'Ad':<20} {'Alis':>8} {'Satis':>8} {'Marj%':>7} {'Stok':>5} {'Durum':<8}")
    print("-" * 78)
    for urun in urunler:
        marj = urun.kar_marji_yuzde()
        durum = urun.stok_durumu()
        print(f"{urun.urun_id:<6} {urun.ad[:20]:<20} {urun.alis_fiyati:>8.2f} {urun.satis_fiyati:>8.2f} {marj:>6.1f}% {urun.stok:>5} {durum:<8}")
    print("-" * 78)


def ozet_yazdir(metrikler):
    """Ozet analiz metriklerini ekrana basar."""
    print(f"Urun Cesidi    : {metrikler['urun_cesidi']}")
    print(f"Toplam Stok Ad. : {metrikler['toplam_stok_adedi']}")
    print(f"Stok Maliyeti   : {metrikler['toplam_maliyet']:.2f} TL")
    print(f"Potansiyel Ciro : {metrikler['potansiyel_ciro']:.2f} TL")
    print(f"Ortalama Marj   : {metrikler['ortalama_marj']:.1f}%%")


def pozitif_sayi_al(mesaj, tam_sayi=False):
    """Kullanicidan hatasiz sekilde pozitif sayi alir."""
    while True:
        ham = input(mesaj).strip().replace(",", ".")
        try:
            deger = int(ham) if tam_sayi else float(ham)
            if deger <= 0:
                print("Lutfen 0 dan buyuk bir deger girin.")
                continue
            return deger
        except ValueError:
            print("Gecersiz sayi girdiniz, tekrar deneyin.")
