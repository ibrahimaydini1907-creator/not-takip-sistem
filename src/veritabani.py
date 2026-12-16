import csv
import os
import sqlite3

DB_YOLU = os.path.join("data", "notlar.db")
CSV_YOLU = os.path.join("data", "notlar.csv")


def baglanti_al():
    """data klasorunu kontrol eder ve SQLite veritabani baglantisi dondurur."""
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_YOLU)
    conn.row_factory = sqlite3.Row
    return conn


def tablo_olustur():
    """ogrenciler tablosunu olusturur ve varsa eski CSV kayitlarini aktarir."""
    with baglanti_al() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS ogrenciler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ad_soyad TEXT NOT NULL,
                ders TEXT NOT NULL,
                vize REAL NOT NULL,
                final REAL NOT NULL,
                devamsizlik INTEGER NOT NULL,
                ortalama REAL NOT NULL,
                durum TEXT NOT NULL
            )
            """
        )
        mevcut_sayi = conn.execute("SELECT COUNT(*) FROM ogrenciler").fetchone()[0]
        if mevcut_sayi == 0 and os.path.exists(CSV_YOLU):
            with open(CSV_YOLU, mode="r", encoding="utf-8") as f:
                okuyucu = csv.DictReader(f)
                for satir in okuyucu:
                    conn.execute(
                        """
                        INSERT INTO ogrenciler (ad_soyad, ders, vize, final, devamsizlik, ortalama, durum)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            satir["ad_soyad"],
                            satir["ders"],
                            float(satir["vize"]),
                            float(satir["final"]),
                            int(satir["devamsizlik"]),
                            float(satir["ortalama"]),
                            satir["durum"],
                        ),
                    )


def kayit_ekle(ogrenci_sozlugu):
    """Ogrenci sozlugunu SQLite veritabanina ekler."""
    tablo_olustur()
    with baglanti_al() as conn:
        conn.execute(
            """
            INSERT INTO ogrenciler (ad_soyad, ders, vize, final, devamsizlik, ortalama, durum)
            VALUES (:ad_soyad, :ders, :vize, :final, :devamsizlik, :ortalama, :durum)
            """,
            ogrenci_sozlugu,
        )


def kayitlari_oku():
    """Veritabanindaki tum ogrenci kayitlarini sozluk listesi olarak dondurur."""
    tablo_olustur()
    with baglanti_al() as conn:
        satirlar = conn.execute("SELECT * FROM ogrenciler ORDER BY id DESC").fetchall()
        return [dict(s) for s in satirlar]


def kayit_sil(kayit_id):
    """Verilen ID numarasına sahip ogrenci kaydini veritabanindan siler."""
    with baglanti_al() as conn:
        conn.execute("DELETE FROM ogrenciler WHERE id = ?", (kayit_id,))
