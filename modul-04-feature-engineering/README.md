# Modul 4 · Feature Engineering dan Pipeline

Membangun ColumnTransformer untuk Titanic dan membandingkan semua fitur dengan subset terpilih.

## Sumber

Pertemuan 4 hlm. 23–25. Modul Machine Learning (160826), §4.16 Praktikum 2 hlm. 34.

## Data

Titanic dari seaborn-data, sesuai materi. Hanya lima kolom yang diperlukan dibaca. Akses internet dibutuhkan saat memuat data.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

F1 semua fitur 0.697; F1 fitur terpilih 0.697.

Sebanyak 4 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

k=5 ditetapkan sebelum evaluasi. Perbandingan SelectKBest, RFE, dan Lasso dari BAB 4 ada di folder BAB. Notebook awal dan CSV pengguna dipertahankan.
