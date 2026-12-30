# Latihan BAB 7 · Perbandingan Tiga Model dengan Stratified CV

Menilai rata-rata F1 dan stabilitas Logistic Regression, Decision Tree, dan KNN pada lipatan yang sama.

## Sumber

Modul Machine Learning (160826), §7.12–7.13 Praktikum 2, hlm. 53–54. Laporan dua model pada Breast Cancer ada di Modul 7.

## Data

Dataset sintetis pada §7.12, 1.000 sampel, 10 fitur, target 70:30, seed 42. Contoh Praktikum 2 memakai X dan y dari bagian tersebut.

## Menjalankan latihan

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/bab-07-evaluasi-model/Latihan.ipynb) atau lihat [notebook di GitHub](Latihan.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

F1 CV tertinggi 0.854 pada Decision Tree; SD terendah 0.017 pada Logistic Regression.

## Batasan

Ini perbandingan internal melalui CV. Tidak ada test terpisah atau klaim skor akhir model terpilih.
