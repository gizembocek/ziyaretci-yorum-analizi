"""Bütün hattı çalıştırır: örnek site -> toplama -> temizleme -> SQLite -> analiz."""
from pathlib import Path

from yorum_analizi import analiz, ornek_site, temizleme, toplayici, veritabani


def main():
    cikti = Path("cikti")
    ilk = ornek_site.site_yaz(cikti / "site")
    surucu = toplayici.tarayici_ac()
    try:
        ham = toplayici.topla(surucu, ilk.resolve().as_uri())
    finally:
        surucu.quit()
    temiz = temizleme.temizle(ham)
    vt = cikti / "yorumlar.db"
    toplam = veritabani.kaydet(temiz, vt)
    print(f"Toplanan: {len(ham)}  Temiz: {len(temiz)}  Veritabanı: {toplam}\n")
    for tablo in (analiz.otel_ozeti(vt), analiz.konu_ozeti(vt)):
        print(tablo.to_string(index=False), "\n")
    analiz.grafik_ciz(vt, cikti / "ozet.png")
    print("Grafik:", cikti / "ozet.png")


if __name__ == "__main__":
    main()
