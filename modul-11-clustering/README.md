# Modul 11 · Clustering

Memilih jumlah cluster dan membandingkan tiga metode segmentasi.

## Sumber

Pertemuan 11 hlm. 25. Modul Machine Learning (160826) §10.12 hlm. 70.

## Data

Data pelanggan sintetis, opsi yang diizinkan BAB 10. Tiga profil simulasi penghasilan dan belanja dibuat dengan seed 42, ditambah titik ekstrem untuk menguji noise.

## Menjalankan praktikum

Buka [Praktikum.ipynb](Praktikum.ipynb). Google Colab: unggah notebook, lalu pilih **Runtime → Run all**. Untuk pengujian lokal, gunakan environment proyek dan kernel Python 3.

## Hasil eksekusi

k=3 memberi silhouette 0.777; DBSCAN menandai 5 titik noise.

Sebanyak 4 sel kode dijalankan berurutan pada Python 3.12 dan struktur notebook diperiksa ulang dengan nbformat.

## Batasan

Profil sintetis mengikuti asumsi simulasi. Silhouette DBSCAN dihitung pada titik non-noise dan cakupannya dilaporkan agar perbandingan dapat ditafsirkan.
