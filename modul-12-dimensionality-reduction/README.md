# Modul 12 · Reduksi Dimensi

Mengukur pengaruh reduksi PCA pada klasifikasi serta membandingkan visualisasi PCA, t-SNE, dan LDA.

## Sumber

Pertemuan 12 hlm. 23–25. Modul Machine Learning (160826), §11.12, hlm. 75–76.

## Data

Digits dari scikit-learn, 64 fitur intensitas piksel dan 10 kelas. Dataset diizinkan untuk ketiga proyeksi.

## Menjalankan praktikum

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/modul-12-dimensionality-reduction/Praktikum.ipynb) atau lihat [notebook di GitHub](Praktikum.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

PCA 90% menghasilkan 31 komponen, akurasi 0.947; tanpa PCA 0.972.

## Batasan

t-SNE menggambarkan kedekatan lokal. Jarak antarkelompok dan orientasi sumbu t-SNE tidak ditafsirkan sebagai besaran global.
