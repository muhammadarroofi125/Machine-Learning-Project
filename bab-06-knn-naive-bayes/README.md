# BAB 6 · KNN, GaussianNB, dan Klasifikasi Spam

Membandingkan dua klasifikator pada Breast Cancer dan menggunakan MultinomialNB untuk satu contoh prediksi teks.

## Sumber

Modul Machine Learning (160826), §6.17 hlm. 47–48. Eksperimen Wine dan sweep k ada di Modul 6.

## Data

Breast Cancer dari scikit-learn untuk Praktikum 1. Enam contoh teks spam/bukan spam dari latihan BAB untuk Praktikum 2.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

Breast Cancer KNN 0.956 dan GaussianNB 0.939; teks diprediksi Spam.

Sebanyak 4 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

Data teks sangat kecil dan prediksi satu kalimat mendemonstrasikan pipeline tanpa estimasi generalisasi. Waktu numerik berupa median 15 ulangan.
