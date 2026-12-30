# BAB 3 · Mean Imputation dan KNN Imputer

Mengukur selisih F1 saat satu model menerima dua strategi imputasi yang berbeda.

## Sumber

Modul Machine Learning (160826), §3.10 Praktikum 1 hlm. 27. Praktikum 2 tentang kelas timpang dikerjakan pada Modul 3.

## Data

Simulasi make_classification dengan 2.000 sampel, delapan fitur, dan kelas 95:5. Missing value disisipkan acak pada 5% sel dengan seed 42.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

F1 test Mean 0.500; KNN 0.500.

Sebanyak 3 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

Missing value acak merupakan asumsi eksperimen. Peringkat tidak langsung berlaku pada kasus missing yang bergantung pada nilai yang tidak terlihat.
