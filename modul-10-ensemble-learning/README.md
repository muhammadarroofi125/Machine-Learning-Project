# Modul 10 · Ensemble Learning

Mengukur pengaruh jumlah pohon, lalu membandingkan empat klasifikator berbasis pohon.

## Sumber

Pertemuan 10, hlm. PDF 24 (tercetak 25). Modul Machine Learning (160826), §9.11–9.12, hlm. 63–64.

## Data

Wine dari scikit-learn, mengikuti contoh BAB 9. Split terstratifikasi 80:20 dipakai untuk semua model.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

Random Forest memperoleh F1 macro CV 0.979; OOB tertinggi pada 100 pohon.

Sebanyak 4 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

OOB dengan sedikit pohon bisa tidak tersedia untuk sebagian sampel. Akurasi test untuk jumlah pohon ditampilkan sebagai perbandingan deskriptif yang diminta soal.
