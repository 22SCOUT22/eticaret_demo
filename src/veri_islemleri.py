"""CSV veri okuma ve yazma islemleri."""

import csv
from pathlib import Path
from src.modeller import Urun


def urunleri_yukle(dosya_yolu):
    """CSV dosyasindaki satirlari okuyup Urun nesnesi listesi dondurur."""
    urunler = []
    yol = Path(dosya_yolu)
    if not yol.exists():
        return urunler

    try:
        with yol.open('r', encoding='utf-8', newline='') as dosya:
            okuyucu = csv.DictReader(dosya)
            for satir in okuyucu:
                if not satir or not satir.get('urun_id'):
                    continue
                try:
                    urun = Urun(
                        urun_id=satir['urun_id'],
                        ad=satir['ad'],
                        alis_fiyati=satir['alis_fiyati'],
                        satis_fiyati=satir['satis_fiyati'],
                        stok=satir['stok'],
                        kritik_stok=satir['kritik_stok'],
                    )
                    urunler.append(urun)
                except (ValueError, KeyError):
                    continue
    except OSError:
        return []

    return urunler


def urunleri_kaydet(dosya_yolu, urunler):
    """Urun listesini CSV dosyasina yazar."""
    yol = Path(dosya_yolu)
    yol.parent.mkdir(parents=True, exist_ok=True)
    alanlar = ['urun_id', 'ad', 'alis_fiyati', 'satis_fiyati', 'stok', 'kritik_stok']

    try:
        with yol.open('w', encoding='utf-8', newline='') as dosya:
            yazici = csv.DictWriter(dosya, fieldnames=alanlar)
            yazici.writeheader()
            for urun in urunler:
                yazici.writerow({
                    'urun_id': urun.urun_id,
                    'ad': urun.ad,
                    'alis_fiyati': urun.alis_fiyati,
                    'satis_fiyati': urun.satis_fiyati,
                    'stok': urun.stok,
                    'kritik_stok': urun.kritik_stok,
                })
        return True
    except OSError:
        return False
