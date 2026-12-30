# Modul 11 · Clustering

Memilih jumlah cluster dan membandingkan tiga metode segmentasi.

## Sumber

Pertemuan 11 hlm. 25. Modul Machine Learning (160826) §10.12 hlm. 70.

## Data

Data pelanggan sintetis, opsi yang diizinkan BAB 10. Tiga profil simulasi penghasilan dan belanja dibuat dengan seed 42, ditambah titik ekstrem untuk menguji noise.

## Menjalankan praktikum

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/modul-11-clustering/Praktikum.ipynb) atau lihat [notebook di GitHub](Praktikum.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

k=3 memberi silhouette 0.777; DBSCAN menandai 5 titik noise.

## Batasan

Profil sintetis mengikuti asumsi simulasi. Silhouette DBSCAN dihitung pada titik non-noise dan cakupannya dilaporkan agar perbandingan dapat ditafsirkan.
