import csv
import os

DOSYA_YOLU = "data/notlar.csv"
BASLIKLAR = ["ad_soyad", "ders", "vize", "final", "devamsizlik", "ortalama", "durum"]


def kayit_ekle(ogrenci_sozlugu):
    os.makedirs("data", exist_ok=True)
    dosya_var = os.path.exists(DOSYA_YOLU)

    with open(DOSYA_YOLU, mode="a", newline="", encoding="utf-8") as dosya:
        yazici = csv.DictWriter(dosya, fieldnames=BASLIKLAR)
        if not dosya_var:
            yazici.writeheader()
        yazici.writerow(ogrenci_sozlugu)


def kayitlari_oku():
    if not os.path.exists(DOSYA_YOLU):
        return []

    with open(DOSYA_YOLU, mode="r", encoding="utf-8") as dosya:
        okuyucu = csv.DictReader(dosya)
        return list(okuyucu)