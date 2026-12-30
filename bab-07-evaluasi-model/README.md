# BAB 7 · Perbandingan Tiga Model dengan Stratified CV

Menilai rata-rata F1 dan stabilitas Logistic Regression, Decision Tree, dan KNN pada lipatan yang sama.

## Sumber

Modul Machine Learning (160826), §7.12–7.13 Praktikum 2, hlm. 53–54. Laporan dua model pada Breast Cancer ada di Modul 7.

## Data

Dataset sintetis pada §7.12, 1.000 sampel, 10 fitur, target 70:30, seed 42. Contoh Praktikum 2 memakai X dan y dari bagian tersebut.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

F1 CV tertinggi 0.854 pada Decision Tree; SD terendah 0.017 pada Logistic Regression.

Sebanyak 3 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

Ini perbandingan internal melalui CV. Tidak ada test terpisah atau klaim skor akhir model terpilih.
