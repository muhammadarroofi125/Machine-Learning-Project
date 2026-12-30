# Modul 3 · Data Preparation dan Kelas Timpang

Membandingkan baseline, SMOTE, undersampling, serta class weight setelah menangani missing values.

## Sumber

Pertemuan 3 hlm. 20–25. Modul Machine Learning (160826), §3.9–3.10 hlm. 26–28, khususnya Praktikum 2.

## Data

Simulasi BAB 3 dengan 2.000 sampel, delapan fitur, kelas 95:5, seed 42. Tambahkan 5% missing value acak.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

Baseline mendapat F1 CV 0.515; recall test tertinggi 0.818 pada Undersampling.

Sebanyak 5 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

Peringkat metode bergantung pada pola missing dan biaya kesalahan. Perbandingan imputer BAB 3 Praktikum 1 berada di folder BAB.
