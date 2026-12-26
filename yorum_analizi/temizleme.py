"""Ham yorumları Pandas ile temizler."""
import pandas as pd


def temizle(ham):
    df = pd.DataFrame(ham, columns=["id", "otel", "puan", "tarih", "metin"])
    df["puan"] = pd.to_numeric(df["puan"].astype(str).str.extract(r"^\s*(\d+)")[0], errors="coerce")
    df["tarih"] = pd.to_datetime(df["tarih"], errors="coerce")
    for sutun in ("otel", "metin"):
        df[sutun] = df[sutun].fillna("").str.replace(r"\s+", " ", regex=True).str.strip()
    df = df.dropna(subset=["puan", "tarih"])
    df = df[df["puan"].between(1, 5) & (df["metin"] != "")]
    df["puan"] = df["puan"].astype(int)
    return df.drop_duplicates("id").reset_index(drop=True)
