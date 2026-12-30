# Modul 3 · Data Preparation dan Kelas Timpang

Membandingkan baseline, SMOTE, undersampling, serta class weight setelah menangani missing values.

## Sumber

Pertemuan 3 hlm. 20–25. Modul Machine Learning (160826), §3.9–3.10 hlm. 26–28, khususnya Praktikum 2.

## Data

Simulasi BAB 3 dengan 2.000 sampel, delapan fitur, kelas 95:5, seed 42. Tambahkan 5% missing value acak.

## Menjalankan praktikum

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/modul-03-data-preparation/Praktikum.ipynb) atau lihat [notebook di GitHub](Praktikum.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

Baseline mendapat F1 CV 0.515; recall test tertinggi 0.818 pada Undersampling.

## Batasan

Peringkat metode bergantung pada pola missing dan biaya kesalahan. Perbandingan imputer BAB 3 Praktikum 1 berada di folder BAB.
