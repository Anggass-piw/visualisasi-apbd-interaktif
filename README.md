# visualisasi-apbd-interaktif

![Language](https://img.shields.io/badge/Language-HTML-E34F26?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Ekonomi%20%26%20UMKM-EC4899?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Visualisasi APBD interaktif: parser/validasi ringkasan APBD, treemap subkategori, diagram Sankey pendapatan-belanja (Plotly), dan dashboard Flask.

![Preview visualisasi-apbd-interaktif](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
