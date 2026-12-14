# Akıllı Not ve Devamsızlık Takip Sistemi

Öğrencilerin vize ve final notları ile devamsızlık günlerini alarak dönem sonu ağırlıklı ortalamalarını hesaplayan, geçme/kalma durumunu belirleyen ve sonuçları kalıcı olarak CSV dosyasına kaydeden modüler Python uygulaması.

## Özellikler
- **Ağırlıklı Not Hesaplama:** Vize (%40) ve final (%60) notlarına göre dönem sonu ortalaması hesaplama.
- **Akademik Kural Kontrolü:** Devamsızlığı 4 günü aşmayan, dönem sonu ortalaması en az **60** ve final notu en az **50** olan öğrencileri `Gecti`; diğerlerini `Kaldi (Not Yetersiz)` veya `Kaldi (Devamsizlik)` olarak sınıflandırma.
- **Kalıcı CSV Depolama:** Girilen tüm kayıtları `data/notlar.csv` dosyasına ekleme ve istenildiğinde listeleme.
- **Hata Yönetimi:** Hatalı girişlere (metin girilmesi, 0-100 dışı not aralığı, negatif devamsızlık, boş isim/ders, eksik dosya) karşı `try/except` koruması.

## Klasör Yapısı
```text
not-takip-sistemi/
├── main.py                  # Ana menü ve kullanıcı etkileşimi
├── requirements.txt         # Bağımlılık bilgisi (yalnızca standart kütüphaneler)
├── README.md                # Proje dokümantasyonu
├── data/
│   └── notlar.csv           # Kayıtların saklandığı veri dosyası
└── src/
    ├── ogrenci.py           # Ogrenci sınıfı ve hesaplama metotları
    └── dosya_islemleri.py   # CSV okuma/yazma fonksiyonları