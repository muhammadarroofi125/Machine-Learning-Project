# Latihan BAB 5 · Cost Complexity Pruning

Menguji pengaruh ccp_alpha terhadap akurasi dan jumlah leaf.

## Sumber

Modul Machine Learning (160826), §5.12 Praktikum 2 hlm. 40–41. Pemilihan lewat CV mengikuti Pertemuan 5 hlm. 24–25.

## Data

Breast Cancer dengan split dan seed identik dengan Modul 5. Daftar alpha diambil dari cost_complexity_pruning_path pada train.

## Menjalankan latihan

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/bab-05-decision-tree/Latihan.ipynb) atau lihat [notebook di GitHub](Latihan.ipynb). Jalankan sel secara berurutan.

## Hasil eksekusi

Alpha 0.005275; leaf 19 → 7; akurasi test 0.930.

## Batasan

Materi BAB memberi contoh pemilihan alpha memakai test. Praktikum ini mengganti sumbu akurasi pada kurva dengan CV train dan mengevaluasi test satu kali pada alpha terpilih.
