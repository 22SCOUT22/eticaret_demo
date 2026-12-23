"""E-ticaret urun veri modeli."""

class Urun:
    """Tek bir e-ticaret urununu ve temel hesaplamalarini temsil eder."""

    def __init__(self, urun_id, ad, alis_fiyati, satis_fiyati, stok, kritik_stok):
        self.urun_id = str(urun_id).strip()
        self.ad = str(ad).strip()
        self.alis_fiyati = float(alis_fiyati)
        self.satis_fiyati = float(satis_fiyati)
        self.stok = int(stok)
        self.kritik_stok = int(kritik_stok)

    def birim_kar(self):
        """Urun basina net kar tutarini dondurur."""
        return self.satis_fiyati - self.alis_fiyati

    def kar_marji_yuzde(self):
        """Satis fiyatina gore kar marji yuzdesini hesaplar."""
        if self.satis_fiyati <= 0:
            return 0.0
        return (self.birim_kar() / self.satis_fiyati) * 100

    def stok_durumu(self):
        """Stok seviyesine gore durum etiketi dondurur."""
        if self.stok <= 0:
            return 'TUKENDI'
        if self.stok <= self.kritik_stok:
            return 'KRITIK'
        return 'NORMAL'

    def stok_degeri(self):
        """Mevcut stokun alis maliyeti uzerinden degerini dondurur."""
        return self.stok * self.alis_fiyati
