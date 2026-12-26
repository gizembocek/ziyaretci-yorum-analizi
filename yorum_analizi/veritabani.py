"""Temiz yorumları SQLite'ta saklar."""
import sqlite3
from contextlib import closing

SEMA = """CREATE TABLE IF NOT EXISTS yorumlar (
    id TEXT PRIMARY KEY,
    otel TEXT NOT NULL,
    puan INTEGER NOT NULL CHECK (puan BETWEEN 1 AND 5),
    tarih TEXT NOT NULL,
    metin TEXT NOT NULL)"""


def kaydet(df, yol):
    """Yeni yorumları ekler, var olanları günceller. Tablodaki toplam kaydı döndürür."""
    satirlar = [(s.id, s.otel, int(s.puan), s.tarih.strftime("%Y-%m-%d"), s.metin) for s in df.itertuples()]
    with closing(sqlite3.connect(yol)) as b, b:
        b.execute(SEMA)
        b.executemany("INSERT OR REPLACE INTO yorumlar VALUES (?, ?, ?, ?, ?)", satirlar)
        return b.execute("SELECT COUNT(*) FROM yorumlar").fetchone()[0]
