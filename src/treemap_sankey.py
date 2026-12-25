"""Visualisasi APBD interaktif: treemap subkategori dan diagram Sankey."""
from pathlib import Path
import plotly.graph_objects as go
from parser import load_apbd, filter_apbd, summarize

ROOT = Path(__file__).resolve().parents[1]


def make_treemap(df=None, tahun=None, pemda=None, kategori="Belanja"):
    df = load_apbd() if df is None else df
    tahun = int(df["tahun"].max()) if tahun is None else tahun
    f = filter_apbd(df, tahun, pemda)
    f = f[f.kategori == kategori]
    g = f.groupby("subkategori")["nilai_miliar"].sum().sort_values(ascending=False).reset_index()
    fig = go.Figure(go.Treemap(labels=g["subkategori"], parents=[""] * len(g), values=g["nilai_miliar"],
                               marker={"colorscale": "YlOrRd"}, texttemplate="%{label}<br>Rp%{value:.1f} M<br>%{percentRoot:.1%}",
                               hovertemplate="%{label}<br>Rp%{value:.2f} miliar<extra></extra>"))
    fig.update_layout(title=f"Komposisi {kategori} per Subkategori - {pemda or 'Semua Pemda'} ({tahun})", margin=dict(t=60, l=10, r=10, b=10))
    return fig


def make_sankey(df=None, tahun=None, pemda=None):
    df = load_apbd() if df is None else df
    tahun = int(df["tahun"].max()) if tahun is None else tahun
    f = filter_apbd(df, tahun, pemda)
    g = f.groupby(["kategori", "subkategori"])["nilai_miliar"].sum().reset_index()
    g = g[g["nilai_miliar"] > 0]
    sources = ["Pendapatan Daerah" if k == "Pendapatan" else "Belanja Daerah" for k in g["kategori"]]
    subs = g["subkategori"].tolist()
    labels = ["Pendapatan Daerah", "Belanja Daerah"] + subs
    idx = {name: i for i, name in enumerate(labels)}
    fig = go.Figure(go.Sankey(node=dict(label=labels, pad=18, thickness=22,
                                        color=["#2e7d32", "#c62828"] + ["#90caf9"] * len(subs)),
                              link=dict(source=[idx[s] for s in sources], target=[idx[s] for s in subs], value=g["nilai_miliar"].tolist(),
                                        color=["rgba(46,125,50,0.35)" if s == "Pendapatan" else "rgba(198,40,40,0.35)" for s in sources])))
    fig.update_layout(title=f"Aliran APBD: Kategori -> Subkategori - {pemda or 'Semua Pemda'} ({tahun})", font=dict(size=11), margin=dict(t=60, l=10, r=10, b=10))
    return fig


def export_html(outdir=ROOT / "assets", tahun=None, pemda=None):
    outdir = Path(outdir); outdir.mkdir(exist_ok=True)
    t = make_treemap(tahun=tahun, pemda=pemda); s = make_sankey(tahun=tahun, pemda=pemda)
    p1, p2 = outdir / "treemap_apbd.html", outdir / "sankey_apbd.html"
    t.write_html(p1); s.write_html(p2)
    return p1, p2


if __name__ == "__main__":
    p1, p2 = export_html()
    print("treemap:", p1)
    print("sankey:", p2)
