# Praktikum Machine Learning

Kumpulan latihan Machine Learning semester 7 dengan notebook Python dan hasil eksekusi yang bisa dipelajari kembali.

## Pertemuan

| Modul | Praktikum |
|---|---|
| 01 | [Konsep dasar dan Iris](modul-01-konsep-dasar-ml/README.md) |
| 02 | [Workflow dan bias–variance](modul-02-workflow-ml/README.md) |
| 03 | [Data preparation](modul-03-data-preparation/README.md) |
| 04 | [Feature engineering dan pipeline](modul-04-feature-engineering/README.md) |
| 05 | [Decision Tree](modul-05-decision-tree/README.md) |
| 06 | [KNN dan Naive Bayes](modul-06-knn-naive-bayes/README.md) |
| 07 | [Evaluasi model](modul-07-evaluasi-model/README.md) |
| 08 | Sumber Pertemuan 8 belum tersedia |
| 09 | [Support Vector Machine](modul-09-support-vector-machine/README.md) |
| 10 | [Ensemble Learning](modul-10-ensemble-learning/README.md) |
| 11 | [Clustering](modul-11-clustering/README.md) |
| 12 | [Reduksi dimensi](modul-12-dimensionality-reduction/README.md) |
| 13 | [Multi-Layer Perceptron](modul-13-mlp/README.md) |
| 14 | [CNN dan transfer learning](modul-14-cnn-transfer-learning/README.md) |

Pertemuan 15 berisi mini project dan berada di luar lingkup kumpulan latihan ini.

## Latihan tambahan modul utama

- [BAB 2 · Studi kasus enam fase CRISP-DM](bab-02-workflow-ml/README.md)
- [BAB 3 · Mean imputation dan KNN Imputer](bab-03-data-preparation/README.md)
- [BAB 4 · Perbandingan teknik seleksi fitur](bab-04-feature-engineering/README.md)
- [BAB 5 · Cost complexity pruning](bab-05-decision-tree/README.md)
- [BAB 6 · KNN, GaussianNB, dan klasifikasi spam](bab-06-knn-naive-bayes/README.md)
- [BAB 7 · Perbandingan tiga model dengan Stratified CV](bab-07-evaluasi-model/README.md)

## Menjalankan notebook

Gunakan Praktikum.ipynb yang dirujuk oleh README tiap folder. Di Google Colab, buka atau unggah notebook lalu pilih **Runtime → Run all**. Instruksi dataset dan dependensi khusus tercantum per modul. Modul 4 dan 14 membutuhkan koneksi untuk mengambil data atau bobot publik pada eksekusi pertama.

Untuk pengujian lokal, buat virtual environment dengan Python 3.12, pasang dependensi dari [requirements.txt](requirements.txt), dan gunakan kernel Python dari environment proyek. Notebook menggunakan NumPy, pandas, Matplotlib, scikit-learn, serta imbalanced-learn atau TensorFlow pada praktikum yang memerlukannya.

Lihat [pemetaan sumber dan soal](MAPPING_TUGAS.md) serta [status pengujian dan penyimpanan](PROGRESS.md).
