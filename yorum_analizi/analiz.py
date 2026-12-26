"""SQLite'taki yorumlardan özet tablolar ve grafik üretir."""
import sqlite3
from contextlib import closing

import pandas as pd

KONULAR = {"Temizlik": "Oda", "Personel": "Personel", "Kahvaltı": "Kahvaltı", "Konum": "Konum"}


def _sorgu(yol, sql, parametreler=()):
    with closing(sqlite3.connect(yol)) as b:
        return pd.read_sql_query(sql, b, params=parametreler)


def otel_ozeti(yol):
    return _sorgu(yol, """SELECT otel, COUNT(*) AS yorum, ROUND(AVG(puan), 2) AS ortalama
                          FROM yorumlar GROUP BY otel ORDER BY ortalama DESC""")


def aylik_ortalama(yol):
    return _sorgu(yol, """SELECT substr(tarih, 1, 7) AS ay, ROUND(AVG(puan), 2) AS ortalama
                          FROM yorumlar GROUP BY ay ORDER BY ay""")


def konu_ozeti(yol):
    """Her konudan söz eden yorumların sayısı ve ortalama puanı."""
    parcalar = []
    for konu, kelime in KONULAR.items():
        s = _sorgu(yol, "SELECT COUNT(*) AS yorum, ROUND(AVG(puan), 2) AS ortalama FROM yorumlar "
                        "WHERE metin LIKE ?", (f"%{kelime}%",))
        parcalar.append(s.assign(konu=konu))
    return pd.concat(parcalar, ignore_index=True)[["konu", "yorum", "ortalama"]]


def grafik_ciz(yol, cikti):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    otel, ay = otel_ozeti(yol), aylik_ortalama(yol)
    sekil, (sol, sag) = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
    cubuk = sol.barh(otel["otel"], otel["ortalama"], color="#2F5D8A")
    sol.bar_label(cubuk, padding=3)
    sol.set(title="Otele göre ortalama puan", xlim=(0, 5))
    sag.plot(ay["ay"], ay["ortalama"], marker="o", color="#2F5D8A")
    sag.set(title="Aylık ortalama puan", ylim=(1, 5))
    sag.tick_params(axis="x", rotation=60)
    for e in (sol, sag):
        e.spines[["top", "right"]].set_visible(False)
    sekil.savefig(cikti, dpi=130)
    plt.close(sekil)
