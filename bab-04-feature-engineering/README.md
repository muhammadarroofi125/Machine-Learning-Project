# Latihan BAB 4 · Perbandingan Teknik Seleksi Fitur

Membandingkan fitur yang terpilih oleh filter, wrapper, dan embedded.

## Sumber

Modul Machine Learning (160826), §4.16 Praktikum 1 hlm. 34. Pipeline Titanic ada di Modul 4.

## Data

Breast Cancer dari scikit-learn sebagai dataset klasifikasi pilihan yang diizinkan. Seleksi dilakukan pada bagian train.

## Menjalankan latihan

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/bab-04-feature-engineering/Latihan.ipynb) atau lihat [notebook di GitHub](Latihan.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

SelectKBest memilih 5 fitur, RFE 5, Lasso 8; irisan ketiganya 2.

## Batasan

SelectKBest dan RFE memilih lima fitur. Lasso dengan alpha 0,025 memilih semua koefisien tak nol dan jumlahnya dapat berbeda. Lasso dipakai sebagai alat pemilihan fitur atas label biner.
