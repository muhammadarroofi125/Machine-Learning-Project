# Modul 12 · Reduksi Dimensi

Mengukur pengaruh reduksi PCA pada klasifikasi serta membandingkan visualisasi PCA, t-SNE, dan LDA.

## Sumber

Pertemuan 12 hlm. 23–25. Modul Machine Learning (160826), §11.12, hlm. 75–76.

## Data

Digits dari scikit-learn, 64 fitur intensitas piksel dan 10 kelas. Dataset diizinkan untuk ketiga proyeksi.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

PCA 90% menghasilkan 31 komponen, akurasi 0.947; tanpa PCA 0.972.

Sebanyak 4 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

t-SNE menggambarkan kedekatan lokal. Jarak antarkelompok dan orientasi sumbu t-SNE tidak ditafsirkan sebagai besaran global.
