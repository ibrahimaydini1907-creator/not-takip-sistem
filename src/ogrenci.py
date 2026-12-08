GECME_NOTU = 60
DEVAMSIZLIK_SINIRI = 4


class Ogrenci:
    def __init__(self, ad_soyad, ders, vize, final, devamsizlik):
        self.ad_soyad = ad_soyad
        self.ders = ders
        self.vize = vize
        self.final = final
        self.devamsizlik = devamsizlik

    def ortalama_hesapla(self):
        return round((self.vize * 0.40) + (self.final * 0.60), 2)

    def durum_belirle(self):
        if self.devamsizlik > DEVAMSIZLIK_SINIRI:
            return "Kaldi (Devamsizlik)"
        if self.ortalama_hesapla() >= GECME_NOTU and self.final >= 50:
            return "Gecti"
        return "Kaldi (Not Yetersiz)"

    def sozluk_olustur(self):
        return {
            "ad_soyad": self.ad_soyad,
            "ders": self.ders,
            "vize": self.vize,
            "final": self.final,
            "devamsizlik": self.devamsizlik,
            "ortalama": self.ortalama_hesapla(),
            "durum": self.durum_belirle()
        }