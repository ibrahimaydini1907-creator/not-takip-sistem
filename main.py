from src.ogrenci import Ogrenci
from src.dosya_islemleri import kayit_ekle, kayitlari_oku


def yeni_kayit_al():
    """Kullanicidan not ve devamsizlik bilgilerini alip CSV dosyasina kaydeder."""
    try:
        ad_soyad = input("Ogrenci Ad Soyad: ").strip()
        ders = input("Ders Adi: ").strip()
        if not ad_soyad or not ders:
            print("Hata: Ogrenci adi ve ders adi bos birakilamaz.")
            return

        vize = float(input("Vize Notu (0-100): "))
        final = float(input("Final Notu (0-100): "))
        devamsizlik = int(input("Devamsizlik Gun Sayisi: "))

        if not (0 <= vize <= 100 and 0 <= final <= 100) or devamsizlik < 0:
            print("Hata: Notlar 0-100 arasinda, devamsizlik 0 veya buyuk olmalidir.")
            return

        ogrenci = Ogrenci(ad_soyad, ders, vize, final, devamsizlik)
        sozluk = ogrenci.sozluk_olustur()
        kayit_ekle(sozluk)
        print(f"Kaydedildi -> Ortalama: {sozluk['ortalama']} | Durum: {sozluk['durum']}")
    except ValueError:
        print("Hata: Lutfen not ve devamsizlik icin gecerli bir sayi giriniz.")


def kayitlari_listele():
    """Kayitli tum ogrenci notlarini ve durumlarini ekrana yazdirir."""
    kayitlar = kayitlari_oku()
    if not kayitlar:
        print("Henuz kayitli ogrenci bulunmuyor.")
        return

    print("\n--- KAYITLI OGRENCI NOTLARI ---")
    for k in kayitlar:
        print(f"{k['ad_soyad']} | {k['ders']} | Ort: {k['ortalama']} | {k['durum']}")


def menu():
    """Uygulama ana menusunu calistirir ve secimleri yonlendirir."""
    while True:
        print("\n1- Ogrenci Notu Ekle\n2- Kayitlari Listele\n3- Cikis")
        secim = input("Seciminiz: ").strip()
        if secim == "1":
            yeni_kayit_al()
        elif secim == "2":
            kayitlari_listele()
        elif secim == "3":
            print("Programdan cikiliyor...")
            break
        else:
            print("Gecersiz secim, 1-3 arasi giriniz.")


if __name__ == "__main__":
    menu()from src.ogrenci import Ogrenci
from src.dosya_islemleri import kayit_ekle, kayitlari_oku


def yeni_kayit_al():
    """Kullanicidan not ve devamsizlik bilgilerini alip CSV dosyasina kaydeder."""
    try:
        ad_soyad = input("Ogrenci Ad Soyad: ").strip()
        ders = input("Ders Adi: ").strip()
        if not ad_soyad or not ders:
            print("Hata: Ogrenci adi ve ders adi bos birakilamaz.")
            return

        vize = float(input("Vize Notu (0-100): "))
        final = float(input("Final Notu (0-100): "))
        devamsizlik = int(input("Devamsizlik Gun Sayisi: "))

        if not (0 <= vize <= 100 and 0 <= final <= 100) or devamsizlik < 0:
            print("Hata: Notlar 0-100 arasinda, devamsizlik 0 veya buyuk olmalidir.")
            return

        ogrenci = Ogrenci(ad_soyad, ders, vize, final, devamsizlik)
        sozluk = ogrenci.sozluk_olustur()
        kayit_ekle(sozluk)
        print(f"Kaydedildi -> Ortalama: {sozluk['ortalama']} | Durum: {sozluk['durum']}")
    except ValueError:
        print("Hata: Lutfen not ve devamsizlik icin gecerli bir sayi giriniz.")


def kayitlari_listele():
    """Kayitli tum ogrenci notlarini ve durumlarini ekrana yazdirir."""
    kayitlar = kayitlari_oku()
    if not kayitlar:
        print("Henuz kayitli ogrenci bulunmuyor.")
        return

    print("\n--- KAYITLI OGRENCI NOTLARI ---")
    for k in kayitlar:
        print(f"{k['ad_soyad']} | {k['ders']} | Ort: {k['ortalama']} | {k['durum']}")


def menu():
    """Uygulama ana menusunu calistirir ve secimleri yonlendirir."""
    while True:
        print("\n1- Ogrenci Notu Ekle\n2- Kayitlari Listele\n3- Cikis")
        secim = input("Seciminiz: ").strip()
        if secim == "1":
            yeni_kayit_al()
        elif secim == "2":
            kayitlari_listele()
        elif secim == "3":
            print("Programdan cikiliyor...")
            break
        else:
            print("Gecersiz secim, 1-3 arasi giriniz.")


if __name__ == "__main__":
    menu()