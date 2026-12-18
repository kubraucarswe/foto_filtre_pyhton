
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np

from src.core import işlemler as F


class FotoFiltre:

    def __init__(self, kok):
        self.kok = kok
        self.kok.title("Foto Filtre")
        self.kok.geometry("1000x750")

        self.dizi = None
        self.orijinal = None
        self.tk_resim = None

        self.cerceve = tk.Frame(kok)
        self.cerceve.pack(pady=10)

        self.resim_etiketi = tk.Label(kok)
        self.resim_etiketi.pack(pady=10)

        tk.Button(
            self.cerceve,
            text="Resim Yükle",
            command=self.ac
        ).pack(side="left", padx=5)

        self._buton_cubugu([
            ("Gri Tonlama", lambda: self.filtre_uygula(F.gri_tonlama)),
            ("Parlaklık", lambda: self.filtre_uygula(lambda d: F.parlaklik(d, 40))),
            ("Negatif", lambda: self.filtre_uygula(F.negatif)),
            ("Eşikleme", lambda: self.filtre_uygula(lambda d: F.esikleme(d, 128))),
            ("Sepya", lambda: self.filtre_uygula(F.sepya)),
            ("Bulanıklaştırma", lambda: self.filtre_uygula(lambda d: F.bulaniklastirma(d, 3))),
            ("Kenar Bulma", lambda: self.filtre_uygula(F.kenar_bulma)),
            ("Sobel Kenar", lambda: self.filtre_uygula(F.sobel_kenar_bulma)),
        ])

        self._buton_cubugu([
            ("Döndür", lambda: self.filtre_uygula(F.dondur)),
            ("Aynalama", lambda: self.filtre_uygula(F.aynalama)),
            ("Keskinleştirme", lambda: self.filtre_uygula(F.keskinlestirme)),
            ("Sıfırla", self.sifirla),
            ("Kaydet", self.kaydet),
        ])

        # Damga alanı
        self.damga_metni = tk.Entry(self.cerceve, width=20)
        self.damga_metni.insert(0, "Foto Filtre")
        self.damga_metni.pack(side="left", padx=5)

        tk.Button(
            self.cerceve,
            text="Damga Ekle",
            command=self.damgala
        ).pack(side="left", padx=5)

        # Parlaklık kaydırıcısı
        self.kaydirici = tk.Scale(
            kok,
            from_=-100,
            to=100,
            orient="horizontal",
            label="Parlaklık Ayarı",
            command=self.kaydir
        )
        self.kaydirici.pack(pady=10)

    def _buton_cubugu(self, butonlar):
        for metin, komut in butonlar:
            tk.Button(
                self.cerceve,
                text=metin,
                command=komut
            ).pack(side="left", padx=3, pady=5)

    def ac(self):
        yol = filedialog.askopenfilename(
            filetypes=[("Resim Dosyaları", "*.png *.jpg *.jpeg *.bmp")]
        )

        if not yol:
            return

        try:
            self.orijinal = F.yukle(yol)
            self.dizi = self.orijinal.copy()
            self.kaydirici.set(0)
            self.resmi_goster()

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

    def resmi_goster(self):
        im = Image.fromarray(self.dizi.astype(np.uint8))
        im.thumbnail((850, 500))

        self.tk_resim = ImageTk.PhotoImage(im)
        self.resim_etiketi.config(image=self.tk_resim)

    def filtre_uygula(self, filtre):
        if self.dizi is None:
            messagebox.showwarning("Uyarı", "Önce bir resim yükleyin.")
            return

        try:
            self.dizi = filtre(self.dizi)
            self.resmi_goster()

        except Exception as hata:
            messagebox.showerror("Filtre Hatası", str(hata))

    def kaydir(self, deger):
        if self.orijinal is None:
            return

        self.dizi = F.parlaklik(self.orijinal, int(deger))
        self.resmi_goster()

    def damgala(self):
        if self.dizi is None:
            messagebox.showwarning("Uyarı", "Önce bir resim yükleyin.")
            return

        try:
            metin = self.damga_metni.get()
            self.dizi = F.damga(self.dizi, metin)
            self.resmi_goster()

        except Exception as hata:
            messagebox.showerror("Damga Hatası", str(hata))

    def sifirla(self):
        if self.orijinal is None:
            messagebox.showwarning("Uyarı", "Önce bir resim yükleyin.")
            return

        self.dizi = self.orijinal.copy()
        self.kaydirici.set(0)
        self.resmi_goster()

    def kaydet(self):
        if self.dizi is None:
            messagebox.showwarning("Uyarı", "Önce bir resim yükleyin.")
            return

        yol = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")]
        )

        if yol:
            try:
                F.kaydet(self.dizi, yol)
                messagebox.showinfo("Başarılı", "Resim kaydedildi!")

            except Exception as hata:
                messagebox.showerror("Kaydetme Hatası", str(hata))


def calistir():
    kok = tk.Tk()
    uygulama = FotoFiltre(kok)
    kok.mainloop()


if __name__ == "__main__":
    calistir()
