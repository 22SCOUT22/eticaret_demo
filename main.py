"""izciSAN - E-Ticaret Stok ve Marj Paneli (Modern Tkinter GUI)."""

from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

from src.analiz import (
    MIN_MARJ_YUZDE,
    dusuk_marjli_urunleri_bul,
    kritik_urunleri_bul,
    ozet_metrikleri_hesapla,
    satis_isle,
)
from src.modeller import Urun
from src.veri_islemleri import urunleri_kaydet, urunleri_yukle

VERI_YOLU = Path("data/urunler.csv")
RENK_ARKA = "#F1F5F9"
RENK_BANNER = "#1E293B"
RENK_TURUNCU = "#F97316"


class StokUygulamasi:
    """E-ticaret stok ve kar marji islemleri icin modern masaustu arayuzu."""

    def __init__(self, pencere: tk.Tk) -> None:
        self.pencere = pencere
        self.pencere.title("izciSAN - E-Ticaret Stok ve Marj Paneli")
        self.pencere.geometry("900x580")
        self.pencere.configure(bg=RENK_ARKA)
        self.urunler = urunleri_yukle(VERI_YOLU)
        self.kart_degerleri: dict[str, tk.StringVar] = {}
        self._stil_ayarla()
        self._arayuz_olustur()
        self.tabloyu_yenile(self.urunler)

    def _stil_ayarla(self) -> None:
        """Tablo ve butonlar icin modern ttk stillerini tanimlar."""
        stil = ttk.Style()
        stil.theme_use("clam")
        stil.configure(
            "Treeview", rowheight=28, font=("Segoe UI", 9),
            background="white", fieldbackground="white"
        )
        stil.configure(
            "Treeview.Heading", font=("Segoe UI", 9, "bold"),
            background="#334155", foreground="white", padding=6
        )
        stil.configure("TButton", font=("Segoe UI", 9, "bold"), padding=6)

    def _arayuz_olustur(self) -> None:
        """Banner, ozet kartlari, tablo ve butonlari yerlestirir."""
        banner = tk.Frame(self.pencere, bg=RENK_BANNER, pady=12)
        banner.pack(fill="x")
        tk.Label(
            banner, text="izciSAN", font=("Segoe UI", 24, "bold"),
            fg=RENK_TURUNCU, bg=RENK_BANNER
        ).pack()
        tk.Label(
            banner, text="E-Ticaret Stok, Kritik Esik ve Kar Marji Paneli",
            font=("Segoe UI", 10), fg="#CBD5E1", bg=RENK_BANNER
        ).pack()

        kart_alani = tk.Frame(self.pencere, bg=RENK_ARKA)
        kart_alani.pack(fill="x", padx=16, pady=12)
        kartlar = (
            ("cesit", "Toplam Urun"), ("stok", "Toplam Stok"),
            ("deger", "Stok Degeri"), ("marj", "Ortalama Marj")
        )
        for i, (anahtar, baslik) in enumerate(kartlar):
            var = tk.StringVar(value="-")
            self.kart_degerleri[anahtar] = var
            kutu = tk.Frame(
                kart_alani, bg="white", bd=1, relief="solid", padx=10, pady=8
            )
            kutu.grid(row=0, column=i, padx=6, sticky="ew")
            kart_alani.columnconfigure(i, weight=1)
            tk.Label(
                kutu, text=baslik, font=("Segoe UI", 8),
                fg="#64748B", bg="white"
            ).pack()
            tk.Label(
                kutu, textvariable=var, font=("Segoe UI", 13, "bold"),
                fg=RENK_BANNER, bg="white"
            ).pack()

        sutunlar = ("id", "ad", "alis", "satis", "marj", "stok", "durum")
        self.tablo = ttk.Treeview(
            self.pencere, columns=sutunlar, show="headings", height=11
        )
        basliklar = (
            ("id", "ID", 70), ("ad", "Urun Adi", 230),
            ("alis", "Alis (TL)", 90), ("satis", "Satis (TL)", 90),
            ("marj", "Marj (%)", 85), ("stok", "Stok", 70),
            ("durum", "Durum", 130)
        )
        for anahtar, metin, genislik in basliklar:
            self.tablo.heading(anahtar, text=metin)
            self.tablo.column(anahtar, width=genislik, anchor="center")
        self.tablo.tag_configure("kritik", background="#FEE2E2", foreground="#991B1B")
        self.tablo.tag_configure("cift", background="#F8FAFC")
        self.tablo.pack(fill="both", expand=True, padx=16, pady=4)

        buton_alani = tk.Frame(self.pencere, bg=RENK_ARKA)
        buton_alani.pack(pady=12)
        butonlar = (
            ("Tum Urunler", lambda: self.tabloyu_yenile(self.urunler)),
            ("Kritik / Dusuk Marj", self.kritik_goster),
            ("Satis Isle", self.satis_penceresi),
            ("Cikis", self.pencere.destroy),
        )
        for sutun, (yazi, komut) in enumerate(butonlar):
            ttk.Button(buton_alani, text=yazi, command=komut).grid(
                row=0, column=sutun, padx=6
            )

    def _kartlari_guncelle(self) -> None:
        """Ustteki ozet kartlarini guncel verilerle yeniler."""
        m = ozet_metrikleri_hesapla(self.urunler)
        cesit = m.get("toplam_cesit", m.get("urun_sayisi", len(self.urunler)))
        stok = m.get("toplam_stok", sum(u.stok for u in self.urunler))
        deger = m.get("toplam_deger", m.get("toplam_stok_degeri", sum(u.stok_degeri() for u in self.urunler)))
        marj = m.get("ortalama_marj", m.get("ort_marj", 0.0))
        self.kart_degerleri["cesit"].set(str(cesit))
        self.kart_degerleri["stok"].set(str(stok))
        self.kart_degerleri["deger"].set(f"{float(deger):.2f} TL")
        self.kart_degerleri["marj"].set(f"%{float(marj):.1f}")

    def tabloyu_yenile(self, liste: list[Urun]) -> None:
        """Urun listesini tabloya renklendirilmis satirlarla yazar."""
        for kayit in self.tablo.get_children():
            self.tablo.delete(kayit)
        for idx, u in enumerate(liste):
            etiket = "kritik" if u.stok <= u.kritik_stok else ("cift" if idx % 2 else "")
            self.tablo.insert(
                "", "end", tags=(etiket,),
                values=(
                    u.urun_id, u.ad, f"{u.alis_fiyati:.2f}",
                    f"{u.satis_fiyati:.2f}", f"{u.kar_marji_yuzde():.1f}",
                    u.stok, u.stok_durumu()
                ),
            )
        self._kartlari_guncelle()

    def kritik_goster(self) -> None:
        """Kritik stok ve dusuk marjli urunleri filtreler."""
        kritik = kritik_urunleri_bul(self.urunler)
        dusuk = dusuk_marjli_urunleri_bul(self.urunler, MIN_MARJ_YUZDE)
        birlesik = {u.urun_id: u for u in kritik + dusuk}
        self.tabloyu_yenile(list(birlesik.values()))

    def satis_penceresi(self) -> None:
        """Secili urun icin satis adedi alma penceresi acar."""
        secili = self.tablo.selection()
        if not secili:
            messagebox.showwarning("Uyari", "Once tablodan bir urun secin.")
            return
        urun_id = str(self.tablo.item(secili[0])["values"][0])
        pencere = tk.Toplevel(self.pencere)
        pencere.title(f"Satis: {urun_id}")
        pencere.geometry("260x130")
        tk.Label(pencere, text="Satis adedi:", font=("Segoe UI", 9)).pack(pady=6)
        giris = tk.Entry(pencere)
        giris.pack(pady=4)

        def onayla() -> None:
            try:
                adet = int(giris.get())
                basarili, mesaj = satis_isle(self.urunler, urun_id, adet)
                if basarili:
                    urunleri_kaydet(VERI_YOLU, self.urunler)
                    self.tabloyu_yenile(self.urunler)
                    messagebox.showinfo("Basarili", mesaj)
                    pencere.destroy()
                else:
                    messagebox.showerror("Hata", mesaj)
            except ValueError:
                messagebox.showerror("Hata", "Gecerli bir tam sayi girin.")

        ttk.Button(pencere, text="Onayla", command=onayla).pack(pady=8)


if __name__ == "__main__":
    kok = tk.Tk()
    StokUygulamasi(kok)
    kok.mainloop()