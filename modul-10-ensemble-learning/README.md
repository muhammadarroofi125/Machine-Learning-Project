# Modul 10 · Ensemble Learning

Mengukur pengaruh jumlah pohon, lalu membandingkan empat klasifikator berbasis pohon.

## Sumber

Pertemuan 10, hlm. PDF 24 (tercetak 25). Modul Machine Learning (160826), §9.11–9.12, hlm. 63–64.

## Data

Wine dari scikit-learn, mengikuti contoh BAB 9. Split terstratifikasi 80:20 dipakai untuk semua model.

## Menjalankan praktikum

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/modul-10-ensemble-learning/Praktikum.ipynb) atau lihat [notebook di GitHub](Praktikum.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

Random Forest memperoleh F1 macro CV 0.979; OOB tertinggi pada 100 pohon.

## Batasan

OOB dengan sedikit pohon bisa tidak tersedia untuk sebagian sampel. Akurasi test untuk jumlah pohon ditampilkan sebagai perbandingan deskriptif yang diminta soal.
