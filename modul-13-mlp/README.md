# Modul 13 · Multi-Layer Perceptron

Menguji tiga arsitektur MLP dan mengukur efek EarlyStopping pada data validasi.

## Sumber

Pertemuan 13, hlm. PDF 22–24. Modul Machine Learning (160826), §12.13–12.14, hlm. 80–82.

## Data

Digits bawaan scikit-learn, dengan train/validation/test terstratifikasi. Fitur dibagi 16, intensitas maksimum pada dataset.

## Menjalankan praktikum

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/modul-13-mlp/Praktikum.ipynb) atau lihat [notebook di GitHub](Praktikum.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

Arsitektur (128, 64, 32) terpilih; pelatihan berhenti pada epoch 33, val_loss minimum pada epoch 28, dan akurasi test 0.975.

## Batasan

Latihan arsitektur memakai 30 epoch sesuai BAB 12. Percobaan EarlyStopping terpisah dengan batas 100 epoch. Hasil dapat berbeda sedikit antarmesin.
