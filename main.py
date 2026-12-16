import tkinter as tk
from tkinter import ttk, messagebox
from src.ogrenci import Ogrenci
from src.veritabani import tablo_olustur, kayit_ekle, kayitlari_oku, kayit_sil


class NotTakipUygulamasi:
    def __init__(self, root):
        self.root = root
        self.root.title("Akıllı Not ve Devamsızlık Takip Sistemi (SQLite)")
        self.root.geometry("980x560")
        self.root.configure(bg="#F1F5F9")

        tablo_olustur()
        self._stil_ayarla()
        self._arayuz_olustur()
        self.tabloyu_yenile()

    def _stil_ayarla(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=28, background="white", fieldbackground="white")
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#1E3A8A", foreground="white")
        style.map("Treeview", background=[("selected", "#2563EB")])

    def _arayuz_olustur(self):
        # Ust Baslik Cubugu
        ust_bar = tk.Frame(self.root, bg="#0F172A", height=58)
        ust_bar.pack(fill="x")
        tk.Label(
            ust_bar,
            text="  Akıllı Not ve Devamsızlık Takip Sistemi  |  SQLite Veritabanı Sürümü",
            bg="#0F172A",
            fg="white",
            font=("Segoe UI", 13, "bold"),
        ).pack(side="left", pady=14, padx=12)

        ana_cerceve = tk.Frame(self.root, bg="#F1F5F9")
        ana_cerceve.pack(fill="both", expand=True, padx=16, pady=16)

        # SOL PANEL: Ogrenci Ekleme Formu
        sol_panel = tk.LabelFrame(
            ana_cerceve,
            text=" Yeni Öğrenci Kaydı ",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg="#1E293B",
            padx=16,
            pady=14,
        )
        sol_panel.pack(side="left", fill="y", padx=(0, 14))

        alanlar = [
            ("Öğrenci Ad Soyad:", "ad"),
            ("Ders Adı:", "ders"),
            ("Vize Notu (0-100):", "vize"),
            ("Final Notu (0-100):", "final"),
            ("Devamsızlık (Gün):", "devamsizlik"),
        ]
        self.girdiler = {}
        for etiket, anahtar in alanlar:
            tk.Label(sol_panel, text=etiket, bg="white", fg="#334155", font=("Segoe UI", 10)).pack(anchor="w", pady=(6, 2))
            entry = tk.Entry(sol_panel, font=("Segoe UI", 10), width=28, relief="solid", bd=1)
            entry.pack(pady=(0, 6), ipady=4)
            self.girdiler[anahtar] = entry

        tk.Button(
            sol_panel,
            text="Hesapla ve Veritabanına Kaydet",
            command=self.kaydet,
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            pady=8,
        ).pack(fill="x", pady=(14, 6))

        tk.Button(
            sol_panel,
            text="Formu Temizle",
            command=self.formu_temizle,
            bg="#E2E8F0",
            fg="#1E293B",
            font=("Segoe UI", 9),
            relief="flat",
            cursor="hand2",
            pady=5,
        ).pack(fill="x")

        # SAG PANEL: Veritabani Kayit Tablosu
        sag_panel = tk.LabelFrame(
            ana_cerceve,
            text=" Veritabanındaki Kayıtlar (data/notlar.db) ",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg="#1E293B",
            padx=12,
            pady=12,
        )
        sag_panel.pack(side="right", fill="both", expand=True)

        # Arama Cubugu
        arama_frame = tk.Frame(sag_panel, bg="white")
        arama_frame.pack(fill="x", pady=(0, 8))
        tk.Label(arama_frame, text="Öğrenci / Ders Ara:", bg="white", font=("Segoe UI", 9, "bold")).pack(side="left")
        self.arama_var = tk.StringVar()
        self.arama_var.trace_add("write", lambda *args: self.tabloyu_yenile())
        tk.Entry(arama_frame, textvariable=self.arama_var, font=("Segoe UI", 10), relief="solid", bd=1, width=26).pack(
            side="left", padx=8, ipady=2
        )

        tk.Button(
            arama_frame,
            text="Seçili Kaydı Sil",
            command=self.secili_sil,
            bg="#DC2626",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=10,
            pady=3,
        ).pack(side="right")

        # Tablo (Treeview)
        sutunlar = ("id", "ad_soyad", "ders", "vize", "final", "devamsizlik", "ortalama", "durum")
        self.tablo = ttk.Treeview(sag_panel, columns=sutunlar, show="headings")
        basliklar = {
            "id": ("ID", 40),
            "ad_soyad": ("Ad Soyad", 145),
            "ders": ("Ders", 115),
            "vize": ("Vize", 55),
            "final": ("Final", 55),
            "devamsizlik": ("Devam.", 60),
            "ortalama": ("Ort.", 60),
            "durum": ("Durum", 145),
        }
        for col, (baslik, genislik) in basliklar.items():
            self.tablo.heading(col, text=baslik)
            self.tablo.column(col, width=genislik, anchor="center" if col not in ("ad_soyad", "ders") else "w")

        self.tablo.tag_configure("gecti", foreground="#15803D")
        self.tablo.tag_configure("kaldi", foreground="#B91C1C")
        self.tablo.pack(fill="both", expand=True)

        self.ozet_label = tk.Label(sag_panel, text="", bg="white", fg="#475569", font=("Segoe UI", 9, "bold"))
        self.ozet_label.pack(anchor="w", pady=(8, 0))

    def kaydet(self):
        ad = self.girdiler["ad"].get().strip()
        ders = self.girdiler["ders"].get().strip()
        if not ad or not ders:
            messagebox.showwarning("Eksik Bilgi", "Öğrenci adı ve ders adı boş bırakılamaz.")
            return

        try:
            vize = float(self.girdiler["vize"].get())
            final = float(self.girdiler["final"].get())
            devamsizlik = int(self.girdiler["devamsizlik"].get())
        except ValueError:
            messagebox.showerror("Hatalı Giriş", "Lütfen vize, final ve devamsızlık için geçerli sayı giriniz.")
            return

        if not (0 <= vize <= 100 and 0 <= final <= 100) or devamsizlik < 0:
            messagebox.showwarning("Geçersiz Aralık", "Notlar 0-100 arasında, devamsızlık 0 veya büyük olmalıdır.")
            return

        ogrenci = Ogrenci(ad, ders, vize, final, devamsizlik)
        sozluk = ogrenci.sozluk_olustur()
        kayit_ekle(sozluk)

        self.formu_temizle()
        self.tabloyu_yenile()
        messagebox.showinfo("Kayıt Başarılı", f"{ad} kaydedildi.\nOrtalama: {sozluk['ortalama']} | Durum: {sozluk['durum']}")

    def secili_sil(self):
        secili = self.tablo.selection()
        if not secili:
            messagebox.showinfo("Seçim Yok", "Silmek için tablodan bir öğrenci seçiniz.")
            return
        degerler = self.tablo.item(secili[0], "values")
        if messagebox.askyesno("Onay", f"{degerler[1]} ({degerler[2]}) kaydı veritabanından silinsin mi?"):
            kayit_sil(degerler[0])
            self.tabloyu_yenile()

    def formu_temizle(self):
        for entry in self.girdiler.values():
            entry.delete(0, tk.END)

    def tabloyu_yenile(self):
        for satir in self.tablo.get_children():
            self.tablo.delete(satir)

        filtre = self.arama_var.get().strip().lower()
        kayitlar = kayitlari_oku()
        gosterilen = 0
        gecen = 0
        for k in kayitlar:
            if filtre and filtre not in k["ad_soyad"].lower() and filtre not in k["ders"].lower():
                continue
            etiket = "gecti" if k["durum"] == "Gecti" else "kaldi"
            if etiket == "gecti":
                gecen += 1
            gosterilen += 1
            self.tablo.insert(
                "",
                tk.END,
                values=(k["id"], k["ad_soyad"], k["ders"], k["vize"], k["final"], k["devamsizlik"], k["ortalama"], k["durum"]),
                tags=(etiket,),
            )
        self.ozet_label.config(text=f"Toplam Kayıt: {gosterilen}   |   Geçen: {gecen}   |   Kalan: {gosterilen - gecen}")


if __name__ == "__main__":
    root = tk.Tk()
    app = NotTakipUygulamasi(root)
    root.mainloop()