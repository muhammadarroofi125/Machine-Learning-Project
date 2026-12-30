# Modul 7 · Evaluasi Model Klasifikasi

Membandingkan Logistic Regression dan Decision Tree dengan metrik, kurva, dan validasi silang yang sama. Menentukan model ketika biaya false negative lebih tinggi.

## Sumber

Pertemuan 7, hlm. 23–25, serta Modul Machine Learning (160826), BAB 7 §7.13 Praktikum 1, hlm. 54.

## Data

Breast Cancer Wisconsin Diagnostic dari load_breast_cancer di scikit-learn. Label 1 asli mewakili benign dan label 0 malignant. Tabel utama mengikuti pengodean bawaan agar sesuai contoh fungsi metrik; keputusan skrining dihitung juga dengan malignant sebagai kelas positif.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

Logistic Regression mendapat F1 CV tertinggi 0.986; Logistic Regression memiliki 1 false negative malignant pada split uji.

Sebanyak 5 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

Skor bergantung pada split dan konfigurasi ini. Analisis malignant adalah konteks latihan klasifikasi, tanpa validasi klinis.
