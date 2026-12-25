# visualisasi-apbd-interaktif

Visualisasi APBD interaktif: parser/validasi ringkasan APBD, treemap subkategori, diagram Sankey pendapatan-belanja (Plotly), dan dashboard Flask.

## Struktur Proyek

```
visualisasi-apbd-interaktif/
├── .gitignore
├── requirements.txt
├── assets/
├── data/
│   ├── apbd_summary.csv
├── src/
│   ├── app.py
│   ├── parser.py
│   ├── treemap_sankey.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/parser.py
python src/treemap_sankey.py
python src/app.py  # demo CLI + ekspor html ke assets/
flask --app src.app run --port 5000  # dashboard
```

HTML interaktif tersimpan di `assets/treemap_apbd.html` dan `assets/sankey_apbd.html`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
