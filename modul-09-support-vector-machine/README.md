# Modul 9 · Support Vector Machine

Membandingkan kernel dan pengaruh C serta gamma pada SVM.

## Sumber

Pertemuan 9, hlm. 24–25. Modul Machine Learning (160826), §8.10–8.11, hlm. 58–59.

## Data

Breast Cancer dari scikit-learn. Evaluasi memakai semua fitur, sedangkan visualisasi memakai mean radius dan mean texture.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

Kernel linear memperoleh F1 CV 0.981 dan F1 test 0.986.

Sebanyak 4 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

Visualisasi dua fitur berasal dari model yang dilatih ulang di ruang dua dimensi. Waktu training bergantung pada perangkat.
