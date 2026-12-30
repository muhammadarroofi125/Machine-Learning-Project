# BAB 4 · Perbandingan Teknik Seleksi Fitur

Membandingkan fitur yang terpilih oleh filter, wrapper, dan embedded.

## Sumber

Modul Machine Learning (160826), §4.16 Praktikum 1 hlm. 34. Pipeline Titanic ada di Modul 4.

## Data

Breast Cancer dari scikit-learn sebagai dataset klasifikasi pilihan yang diizinkan. Seleksi dilakukan pada bagian train.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

SelectKBest memilih 5 fitur, RFE 5, Lasso 8; irisan ketiganya 2.

Sebanyak 3 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

SelectKBest dan RFE memilih lima fitur. Lasso dengan alpha 0,025 memilih semua koefisien tak nol dan jumlahnya dapat berbeda. Lasso dipakai sebagai alat pemilihan fitur atas label biner.
