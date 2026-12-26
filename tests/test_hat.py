from yorum_analizi import analiz, ornek_site, temizleme, toplayici, veritabani


def ham_yorumlar(tmp_path, adet=60):
    ornek_site.site_yaz(tmp_path / "site", adet=adet)
    sayfalar = sorted((tmp_path / "site").glob("*.html"))
    return [y for s in sayfalar for y in toplayici.sayfayi_ayikla(s.read_text(encoding="utf-8"))]


def test_ayiklama_butun_kartlari_bulur(tmp_path):
    ham = ham_yorumlar(tmp_path)
    assert len(ham) == 65  # 60 yorum + 5 tekrar
    assert ham[0]["puan"].endswith("/5")


def test_temizleme_tekrar_ve_bozuk_kayitlari_atar():
    iyi = {"id": "a", "otel": " X  Otel ", "puan": "4/5", "tarih": "2024-02-01", "metin": "İyi   oda"}
    ham = [iyi, iyi, {**iyi, "id": "b", "puan": "yok"}, {**iyi, "id": "c", "tarih": "?"},
           {**iyi, "id": "d", "metin": " "}, {**iyi, "id": "e", "puan": "9/5"}]
    df = temizleme.temizle(ham)
    assert df["id"].tolist() == ["a"]
    assert (df.loc[0, "otel"], df.loc[0, "metin"], df.loc[0, "puan"]) == ("X Otel", "İyi oda", 4)


def test_bos_girdi():
    assert temizleme.temizle([]).empty


def test_kaydet_iki_kez_calisinca_cogaltmaz(tmp_path):
    df = temizleme.temizle(ham_yorumlar(tmp_path))
    vt = tmp_path / "t.db"
    assert veritabani.kaydet(df, vt) == veritabani.kaydet(df, vt) == 60


def test_analiz(tmp_path):
    df = temizleme.temizle(ham_yorumlar(tmp_path))
    vt = tmp_path / "t.db"
    veritabani.kaydet(df, vt)
    ozet = analiz.otel_ozeti(vt)
    assert ozet["yorum"].sum() == 60
    assert ozet["ortalama"].between(1, 5).all()
    assert len(analiz.konu_ozeti(vt)) == 4
    analiz.grafik_ciz(vt, tmp_path / "g.png")
    assert (tmp_path / "g.png").stat().st_size > 0
