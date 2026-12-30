# Modul 5 · Decision Tree dan Pre-Pruning

Menguji kedalaman dan minimum sampel leaf, lalu mengevaluasi pohon terpilih.

## Sumber

Pertemuan 5 hlm. 14, 23–25. Modul Machine Learning (160826) §5.11–5.12 Praktikum 1 hlm. 39–40.

## Data

Breast Cancer Wisconsin Diagnostic dari scikit-learn. Split 80:20, stratifikasi, seed 42.

## Menjalankan praktikum

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/modul-05-decision-tree/Praktikum.ipynb) atau lihat [notebook di GitHub](Praktikum.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

CV 0.932, test 0.895, dan 4 leaf.

## Batasan

Hyperparameter dipilih dari CV sesuai slide. Test final hanya dilaporkan untuk konfigurasi terpilih. Cost complexity pruning di folder BAB 5.
