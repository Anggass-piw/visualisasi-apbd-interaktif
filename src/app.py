"""Dashboard visualisasi APBD interaktif (Flask + Plotly)."""
import sys
from pathlib import Path
from flask import Flask, jsonify, request
from plotly.offline import get_plotlyjs

sys.path.insert(0, str(Path(__file__).parent))
import parser as apbd_parser
from treemap_sankey import make_treemap, make_sankey, export_html

ROOT = Path(__file__).resolve().parents[1]
app = Flask(__name__)
_DF = None


def data():
    global _DF
    if _DF is None:
        _DF = apbd_parser.load_apbd()
    return _DF


@app.get("/api/summary")
def api_summary():
    tahun = request.args.get("tahun", type=int)
    pemda = request.args.get("pemda")
    s = apbd_parser.summarize(data(), tahun, pemda)
    return jsonify({k: (v.to_dict("records") if hasattr(v, "to_dict") else v) for k, v in s.items()})


@app.get("/api/growth")
def api_growth():
    return jsonify(apbd_parser.growth(data(), request.args.get("pemda")).to_dict("records"))


@app.get("/")
def index():
    tahun = request.args.get("tahun", type=int) or int(data()["tahun"].max())
    pemda = request.args.get("pemda") or None
    treemap = make_treemap(data(), tahun, pemda).to_html(full_html=False, include_plotlyjs=False)
    sankey = make_sankey(data(), tahun, pemda).to_html(full_html=False, include_plotlyjs=False)
    s = apbd_parser.summarize(data(), tahun, pemda)
    opts = "".join(f'<option value="{p}" {"selected" if p == pemda else ""}>{p}</option>' for p in s["pemda_tersedia"])
    topts = "".join(f'<option value="{t}" {"selected" if t == tahun else ""}>{t}</option>' for t in s["tahun_tersedia"])
    return f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Visualisasi APBD Interaktif</title>
<script>{get_plotlyjs()}</script><style>body{{font-family:system-ui,Arial,sans-serif;margin:24px;background:#fafafa;color:#212121}}
h1{{font-size:22px}} .cards{{display:flex;gap:12px;flex-wrap:wrap;margin:14px 0}} .card{{background:#fff;border:1px solid #e0e0e0;border-radius:8px;padding:12px 16px;min-width:170px}}
.card b{{display:block;font-size:20px;margin-top:4px}} form{{display:flex;gap:8px;align-items:center;margin-bottom:8px}}</style></head>
<body><h1>Visualisasi APBD Interaktif</h1>
<form method="get"><label>Tahun <select name="tahun" onchange="this.form.submit()">{topts}</select></label>
<label>Pemda <select name="pemda" onchange="this.form.submit()"><option value="">Semua Pemda</option>{opts}</select></label></form>
<div class="cards"><div class="card">Pendapatan<b>Rp {s['pendapatan_miliar']:.1f} M</b></div><div class="card">Belanja<b>Rp {s['belanja_miliar']:.1f} M</b></div>
<div class="card">Surplus / Defisit<b>Rp {s['surplus_defisit_miliar']:.1f} M</b></div><div class="card">Rasio Belanja/Pendapatan<b>{s['rasio_belanja_pendapatan']}</b></div></div>
{treemap}{sankey}</body></html>"""


if __name__ == "__main__":
    df = data()
    s = apbd_parser.summarize(df, int(df["tahun"].max()))
    print("ringkasan APBD", int(df["tahun"].max()), ":", {k: s[k] for k in ["pendapatan_miliar", "belanja_miliar", "surplus_defisit_miliar", "rasio_belanja_pendapatan"]})
    print("belanja terbesar:", s["detail_subkategori"][s["detail_subkategori"].kategori == "Belanja"].head(3)[["subkategori", "nilai_miliar"]].to_dict("records"))
    print("ekspor html:", export_html())
    print("Jalankan: python src/app.py lalu flask --app src.app run --port 5000")
