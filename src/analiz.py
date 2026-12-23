"""E-ticaret stok ve kar marji analiz fonksiyonlari."""

MIN_MARJ_YUZDE = 20.0


def kritik_urunleri_bul(urunler):
    """Stok durumu KRITIK veya TUKENDI olan urunleri dondurur."""
    kritik_liste = []
    for urun in urunler:
        if urun.stok_durumu() != "NORMAL":
            kritik_liste.append(urun)
    return kritik_liste


def dusuk_marjli_urunleri_bul(urunler, esik_yuzde=MIN_MARJ_YUZDE):
    """Esik degerin altinda kar marjina sahip urunleri dondurur."""
    dusuk_liste = []
    for urun in urunler:
        if urun.kar_marji_yuzde() < esik_yuzde:
            dusuk_liste.append(urun)
    return dusuk_liste


def ozet_metrikleri_hesapla(urunler):
    """Toplam urun, stok maliyeti, potansiyel ciro ve ortalama marji hesaplar."""
    toplam_adet = 0
    toplam_maliyet = 0.0
    potansiyel_ciro = 0.0
    marj_toplami = 0.0

    for urun in urunler:
        toplam_adet += urun.stok
        toplam_maliyet += urun.stok_degeri()
        potansiyel_ciro += urun.stok * urun.satis_fiyati
        marj_toplami += urun.kar_marji_yuzde()

    ortalama_marj = (marj_toplami / len(urunler)) if urunler else 0.0
    return {
        "urun_cesidi": len(urunler),
        "toplam_stok_adedi": toplam_adet,
        "toplam_maliyet": toplam_maliyet,
        "potansiyel_ciro": potansiyel_ciro,
        "ortalama_marj": ortalama_marj,
    }


def satis_isle(urunler, urun_id, adet):
    """Belirtilen urun icin stok dusumu ve satis tutari hesaplar."""
    if adet <= 0:
        return False, "Adet 0 dan buyuk olmali.", 0.0

    for urun in urunler:
        if urun.urun_id.upper() == urun_id.strip().upper():
            if urun.stok < adet:
                return False, "Yetersiz stok.", 0.0
            urun.stok -= adet
            tutar = adet * urun.satis_fiyati
            return True, "Satis kaydedildi.", tutar

    return False, "Urun bulunamadi.", 0.0
