"""Parser dan validasi data ringkasan APBD."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ["tahun", "pemda", "kategori", "subkategori", "nilai_rp"]
KATEGORI = ["Pendapatan", "Belanja"]


def load_apbd(path=ROOT / "data/apbd_summary.csv"):
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"kolom wajib tidak ada: {missing}")
    df["nilai_rp"] = pd.to_numeric(df["nilai_rp"], errors="coerce")
    if df["nilai_rp"].isna().any():
        raise ValueError("ada nilai_rp yang tidak valid")
    if not set(df["kategori"]).issubset(set(KATEGORI)):
        raise ValueError("kategori harus Pendapatan atau Belanja")
    df["nilai_miliar"] = (df["nilai_rp"] / 1e9).round(2)
    return df


def filter_apbd(df, tahun=None, pemda=None):
    out = df
    if tahun is not None:
        out = out[out["tahun"] == int(tahun)]
    if pemda is not None:
        out = out[out["pemda"] == pemda]
    return out.copy()


def summarize(df, tahun=None, pemda=None):
    f = filter_apbd(df, tahun, pemda)
    total = f.groupby(["kategori", "pemda"])["nilai_miliar"].sum().reset_index()
    by_sub = f.groupby(["kategori", "subkategori"])["nilai_miliar"].sum().sort_values(ascending=False).reset_index()
    pendapatan = float(f[f.kategori == "Pendapatan"]["nilai_miliar"].sum())
    belanja = float(f[f.kategori == "Belanja"]["nilai_miliar"].sum())
    return {"pendapatan_miliar": round(pendapatan, 2), "belanja_miliar": round(belanja, 2),
            "surplus_defisit_miliar": round(pendapatan - belanja, 2),
            "rasio_belanja_pendapatan": round(belanja / pendapatan, 3) if pendapatan else None,
            "total_per_kategori": total, "detail_subkategori": by_sub,
            "tahun_tersedia": sorted(df["tahun"].unique().tolist()), "pemda_tersedia": sorted(df["pemda"].unique().tolist())}


def growth(df, pemda=None):
    f = df if pemda is None else df[df.pemda == pemda]
    g = f.groupby(["tahun", "kategori"])["nilai_rp"].sum().unstack()
    out = g.pct_change().mul(100).round(2)
    return out.reset_index()


if __name__ == "__main__":
    df = load_apbd()
    s = summarize(df, tahun=int(df["tahun"].max()))
    print("data:", len(df), "baris | tahun:", s["tahun_tersedia"], "| pemda:", len(s["pemda_tersedia"]))
    print("ringkasan terbaru: pendapatan", s["pendapatan_miliar"], "miliar | belanja", s["belanja_miliar"], "miliar | selisih", s["surplus_defisit_miliar"])
