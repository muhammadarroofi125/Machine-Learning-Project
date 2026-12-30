# Latihan BAB 6 · KNN, GaussianNB, dan Klasifikasi Spam

Membandingkan dua klasifikator pada Breast Cancer dan menggunakan MultinomialNB untuk satu contoh prediksi teks.

## Sumber

Modul Machine Learning (160826), §6.17 hlm. 47–48. Eksperimen Wine dan sweep k ada di Modul 6.

## Data

Breast Cancer dari scikit-learn untuk Praktikum 1. Enam contoh teks spam/bukan spam dari latihan BAB untuk Praktikum 2.

## Menjalankan latihan

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/bab-06-knn-naive-bayes/Latihan.ipynb) atau lihat [notebook di GitHub](Latihan.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

Breast Cancer KNN 0.956 dan GaussianNB 0.939; teks diprediksi Spam.

## Batasan

Data teks sangat kecil dan prediksi satu kalimat mendemonstrasikan pipeline tanpa estimasi generalisasi. Waktu numerik berupa median 15 ulangan.
