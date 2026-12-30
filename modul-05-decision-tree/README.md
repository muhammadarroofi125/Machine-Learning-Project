# Modul 5 · Decision Tree dan Pre-Pruning

Menguji kedalaman dan minimum sampel leaf, lalu mengevaluasi pohon terpilih.

## Sumber

Pertemuan 5 hlm. 14, 23–25. Modul Machine Learning (160826) §5.11–5.12 Praktikum 1 hlm. 39–40.

## Data

Breast Cancer Wisconsin Diagnostic dari scikit-learn. Split 80:20, stratifikasi, seed 42.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

CV 0.932, test 0.895, dan 4 leaf.

Sebanyak 4 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

Hyperparameter dipilih dari CV sesuai slide. Test final hanya dilaporkan untuk konfigurasi terpilih. Cost complexity pruning di folder BAB 5.
