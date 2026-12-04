# Prediksi customer churn pada layanan telekomunikasi

Mini Project Machine Learning — komparasi Decision Tree, Random Forest, dan Support Vector Machine berbasis CRISP-DM. Data IBM menggambarkan pelanggan perusahaan fiktif.

## Pemeriksaan hasil

1. Buka laporan/Laporan_Telco_Final.pdf atau sunting DOCX dengan nama yang sama.
2. Notebook notebooks/Telco_Customer_Churn_Prediction.ipynb memuat keluaran. Sel 61–65 melanjutkan persiapan data, 66–69 menjalankan pemodelan, 70–71 mengevaluasi, dan 72–73 memeriksa paket aplikasi.
3. Bahan demo dan catatan pembicara tersedia pada presentasi/Presentasi_Telco_Final.pptx.
4. results/metrics/cv_summary.csv memuat perbandingan 13 baris termasuk pembanding. holdout.json hanya untuk pemenang yang dipilih sebelumnya.

## Streamlit di Windows

Ekstrak ZIP seluruhnya. Dengan Python 3.12 dan Python Launcher tersedia, klik dua kali Jalankan_Streamlit.bat dari folder induk. Peluncur membuat lingkungan .venv, memasang dependensi yang ditetapkan, lalu menjalankan server lokal. Instalasi pertama membutuhkan internet. Buka alamat yang ditampilkan terminal. Tekan Ctrl+C untuk berhenti. Model terlatih sudah disertakan.

Alternatif dari PowerShell di folder proyek:

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -m streamlit run deployment/app.py --server.address 127.0.0.1

Di Linux/macOS, buat dan aktifkan venv Python 3.12, lalu gunakan python -m pip install -r requirements.txt dan python -m streamlit run deployment/app.py --server.address 127.0.0.1. Gunakan berkas model tepercaya. Model dan aplikasi telah diuji dengan Python 3.12.16. Formulir bawaan menghasilkan kelas berpotensi berhenti dengan skor 0,847. Skor belum dikalibrasi.

## Google Colab dan reproduksi

1. Gunakan salinan hasil ekstraksi di My Drive dengan nama tepat Mini-Project-Telco-Customer-Churn. Root berisi empat modul telco_*.py serta dataset, results, model, deployment dan notebooks. Cadangkan folder lama sebelum mengganti isinya.
2. Buka .ipynb dengan Colab. Untuk meninjau hasil, cukup buka keluaran tersimpan. Untuk mereproduksi, gunakan salinan kerja karena eksekusi akan menulis ulang artefak. Sel 1 memasang Drive dengan otorisasi pengguna; sel 2 menetapkan PROJECT_DIR.
3. Gunakan runtime CPU. Versi historis tercatat pada sel 6; versi eksperimen final pada results/metrics/protocol.json dan requirements.txt. Untuk menyamakan versi, pasang dependensi pada runtime Python kompatibel, mulai ulang kernel dan jalankan sel berurutan. Perbedaan lingkungan dapat mengubah hasil numerik atau model biner. Joblib yang disertakan ditujukan untuk scikit-learn 1.8.0.
4. Untuk notebook lokal, gunakan kernel Python 3.12 dengan Jupyter/IPython dan dependensi proyek. Lewati sel pemasangan Drive dan ganti jalur PROJECT_DIR pada salinan sel 2 ke folder proyek. Pengujian lokal menggunakan Linux dan akhir baris LF untuk manifest.
5. Evaluasi yang dilaporkan berasal dari satu evaluasi pemenang pada data uji. Eksperimen baru yang menyesuaikan keputusan setelah melihat hasil ini memerlukan data validasi lain.

## Data dan bukti

CSV IBM: https://github.com/IBM/telco-customer-churn-on-icp4d/blob/master/data/Telco-Customer-Churn.csv. SHA-256 berkas asli: 16320c9c1ec72448db59aa0a26a0b95401046bef5d02fd3aeb906448e3055e91. Manifest split di results/split_indices.csv mencatat 5.634 data latih dan 1.409 data uji.

Dua skenario dan tiga algoritma diuji pada lima lipatan yang sama dengan seed 42. Sepuluh kandidat per pencarian. RF A dengan 19 fitur asli memperoleh F1 CV 0,6349 dan F1 uji 0,6295. Data uji hanya untuk evaluasi akhir. Parameter, waktu, skor per kandidat dan lipatan, serta keputusan sebelum evaluasi tersedia di results/metrics.

Folder results/tables berisi 52 tabel. results/figures berisi grafik dan tangkapan layar. model berisi pipeline siap pakai beserta metadata. deployment/app.py menggunakan skema yang sama dan tidak menyimpan profil ke disk. Catatan final ada di akhir PROGRESS.md.

Arsip pribadi ini berisi materi kuliah, identitas akademik, serta hasil per baris. Untuk publikasi repositori, ikuti GITHUB_GUIDELINES.md, terutama pemilihan berkas dan hak distribusi.
