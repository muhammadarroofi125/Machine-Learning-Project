# Modul 6 · KNN dan Gaussian Naive Bayes

Membandingkan akurasi, waktu fit, dan waktu prediksi, serta menguji k=1–20 lewat CV.

## Sumber

Pertemuan 6 hlm. 24–25. Modul Machine Learning (160826), contoh Wine §6.16 hlm. 46–47.

## Data

Wine bawaan scikit-learn. Split 80:20 terstratifikasi, seed 42.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

KNN 0.972, GaussianNB 0.972; sweep terbaik k=13.

Sebanyak 4 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

Waktu adalah median 15 pengukuran dan dapat berbeda menurut mesin. Tugas Breast Cancer dan teks spam ada di BAB 6.
