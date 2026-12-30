# Modul 6 · KNN dan Gaussian Naive Bayes

Membandingkan akurasi, waktu fit, dan waktu prediksi, serta menguji k=1–20 lewat CV.

## Sumber

Pertemuan 6 hlm. 24–25. Modul Machine Learning (160826), contoh Wine §6.16 hlm. 46–47.

## Data

Wine bawaan scikit-learn. Split 80:20 terstratifikasi, seed 42.

## Menjalankan praktikum

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/modul-06-knn-naive-bayes/Praktikum.ipynb) atau lihat [notebook di GitHub](Praktikum.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

KNN 0.972, GaussianNB 0.972; sweep terbaik k=13.

## Batasan

Waktu adalah median 15 pengukuran dan dapat berbeda menurut mesin. Tugas Breast Cancer dan teks spam ada di BAB 6.
