# Modul 14 · CNN dan Transfer Learning

Membandingkan CNN dari nol dan MobileNetV2 frozen pada subset CIFAR-10 yang sama serta memeriksa operasi convolution manual.

## Sumber

Pertemuan 14 hlm. PDF 24–28. Modul Machine Learning (160826), §13.11–13.12, hlm. 86–88.

## Data

CIFAR-10 resmi dari Keras. Ambil 500 citra per kelas dari train resmi, kemudian bagi 80:20 menjadi train dan validation. Ambil 100 citra per kelas dari test resmi. MobileNetV2 menggunakan bobot ImageNet yang diunduh oleh Keras.

## Menjalankan praktikum

[Buka di Google Colab](https://colab.research.google.com/github/muhammadarroofi125/Machine-Learning-Project/blob/main/modul-14-cnn-transfer-learning/Praktikum.ipynb) atau lihat [notebook di GitHub](Praktikum.ipynb). Jalankan sel secara berurutan. Runtime GPU opsional. Koneksi diperlukan untuk mengambil CIFAR-10 dan bobot MobileNetV2.

## Hasil eksekusi

Akurasi test CNN dari nol 0.521; MobileNetV2 frozen 0.852. Pelatihan tercepat pada pengukuran ini adalah CNN dari nol.

## Batasan

Pakai 6 epoch untuk tiap head/model sebagai anggaran eksperimen yang sama. Ukuran input berbeda sesuai model, 32×32 untuk CNN dan 160×160 untuk MobileNetV2. Waktu pada tabel diukur dengan CPU, bergantung pada perangkat, serta mencakup satu kali ekstraksi fitur train dan validation pada MobileNetV2.
