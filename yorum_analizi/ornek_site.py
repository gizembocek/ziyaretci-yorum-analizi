"""Kurgusal yorumlardan oluşan, sayfalı bir HTML site üretir. Gerçek kişi ya da otel verisi içermez."""
import html
import random
from datetime import date, timedelta
from pathlib import Path

OTELLER = ["Örnek Otel Deniz", "Örnek Otel Yayla", "Örnek Otel Şehir"]
OLUMLU = ["Oda çok temizdi", "Personel güler yüzlüydü", "Kahvaltı çok güzeldi", "Konumu harikaydı"]
OLUMSUZ = ["Oda kirliydi", "Personel ilgisizdi", "Kahvaltı yetersizdi", "Konumu merkeze uzaktı"]


def yorum_uret(adet=300, tohum=42):
    r = random.Random(tohum)
    for i in range(1, adet + 1):
        puan = r.choices([1, 2, 3, 4, 5], weights=[8, 10, 20, 32, 30])[0]
        olumlu_sayisi = {1: 0, 2: 0, 3: 1, 4: 2, 5: 2}[puan]
        cumleler = r.sample(OLUMLU, olumlu_sayisi) + r.sample(OLUMSUZ, 2 - olumlu_sayisi)
        yield {"id": f"y{i:04d}", "otel": r.choice(OTELLER), "puan": puan,
               "tarih": (date(2024, 1, 1) + timedelta(days=r.randrange(365))).isoformat(),
               "metin": ".  ".join(cumleler) + "."}


def site_yaz(klasor, adet=300, sayfa_boyu=25):
    klasor = Path(klasor)
    klasor.mkdir(parents=True, exist_ok=True)
    yorumlar = list(yorum_uret(adet))
    yorumlar += yorumlar[:5]  # temizleme adımını sınamak için bilerek eklenen tekrarlar
    sayfalar = [yorumlar[i:i + sayfa_boyu] for i in range(0, len(yorumlar), sayfa_boyu)]
    for no, grup in enumerate(sayfalar, 1):
        kartlar = "\n".join(
            f'<article class="yorum" data-id="{y["id"]}"><h2 class="otel">{html.escape(y["otel"])}</h2>'
            f'<span class="puan">{y["puan"]}/5</span> <time>{y["tarih"]}</time>'
            f'<p class="metin">{html.escape(y["metin"])}</p></article>' for y in grup)
        sonraki = f'<a class="sonraki" href="sayfa{no + 1}.html">Sonraki</a>' if no < len(sayfalar) else ""
        (klasor / f"sayfa{no}.html").write_text(
            f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>Örnek yorumlar {no}</title>'
            f"<body>{kartlar}{sonraki}</body></html>", encoding="utf-8")
    return klasor / "sayfa1.html"
