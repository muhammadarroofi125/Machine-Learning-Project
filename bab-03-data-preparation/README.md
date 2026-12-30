# Latihan BAB 3 · Mean Imputation dan KNN Imputer

Mengukur selisih F1 saat satu model menerima dua strategi imputasi yang berbeda.

## Sumber

Modul Machine Learning (160826), §3.10 Praktikum 1 hlm. 27. Praktikum 2 tentang kelas timpang dikerjakan pada Modul 3.

## Data

Simulasi make_classification dengan 2.000 sampel, delapan fitur, dan kelas 95:5. Missing value disisipkan acak pada 5% sel dengan seed 42.

## Menjalankan latihan

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/bab-03-data-preparation/Latihan.ipynb) atau lihat [notebook di GitHub](Latihan.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

F1 test Mean 0.500; KNN 0.500.

## Batasan

Missing value acak merupakan asumsi eksperimen. Peringkat tidak langsung berlaku pada kasus missing yang bergantung pada nilai yang tidak terlihat.
