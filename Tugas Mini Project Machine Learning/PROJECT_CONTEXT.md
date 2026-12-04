# PROJECT_CONTEXT.md — Konteks ilmiah dan teknis

Versi handover 3 Desember 2026. Baca AGENTS.md dahulu. Catatan ini berisi keputusan yang telah disepakati dan rencana lanjutan; status masing-masing terdapat di PROGRESS.md. Sumber utama: notebook Step 3.4, CSV IBM, modul utama dan Pertemuan 15, serta dokumen laporan V1/V2 yang tersedia saat handover. DOCX terbaru setelah D.3 belum tersedia untuk diperiksa di sesi penyusunan paket.

## 1. Identitas dan tujuan

**Judul (jangan diubah):** Komparasi Algoritma Decision Tree, Random Forest, dan Support Vector Machine untuk Prediksi Customer Churn pada Layanan Telekomunikasi Berbasis Streamlit.

Mahasiswa Teknik Informatika semester 7. Mata kuliah Machine Learning. Dataset publik telah memperoleh persetujuan dosen berdasarkan percakapan proyek. Metodologi CRISP-DM enam fase (Business Understanding, Data Understanding, Data Preparation, Modeling, Evaluation, Deployment); Fase 7 tambahan adalah dokumentasi/presentasi/GitHub, bukan fase resmi ketujuh CRISP-DM. Fokus klasifikasi biner pelanggan yang berhenti berlangganan dan dukungan prioritas retensi, bukan pembuktian kausalitas atau sistem keputusan otomatis perusahaan nyata.

### Rumusan masalah (BAB I B, dipertahankan)
1. Bagaimana karakteristik pelanggan yang berkaitan dengan terjadinya customer churn berdasarkan hasil eksplorasi dan analisis data pada dataset IBM Telco Customer Churn?
2. Bagaimana penerapan algoritma Decision Tree, Random Forest, dan Support Vector Machine dalam mengidentifikasi pelanggan layanan telekomunikasi yang berpotensi mengalami customer churn?
3. Bagaimana pengaruh penerapan hyperparameter tuning terhadap performa masing-masing algoritma dalam mendeteksi pelanggan yang berpotensi berhenti berlangganan?
4. Bagaimana hasil komparasi performa ketiga algoritma berdasarkan metrik evaluasi yang digunakan, serta algoritma manakah yang paling sesuai untuk mendukung identifikasi risiko customer churn dengan mempertimbangkan ketidakseimbangan kelas pada dataset?
5. Bagaimana mengimplementasikan model Machine Learning terpilih ke dalam prototipe aplikasi prediksi customer churn berbasis Streamlit sebagai pendukung analisis risiko dan penentuan prioritas retensi pelanggan telekomunikasi?

### Tujuan khusus (BAB I C)
1. Mengidentifikasi dan menganalisis karakteristik pelanggan yang berkaitan dengan terjadinya customer churn melalui proses eksplorasi dan analisis data pada dataset IBM Telco Customer Churn.
2. Menerapkan algoritma Decision Tree, Random Forest, dan Support Vector Machine untuk membangun model klasifikasi dalam mengidentifikasi pelanggan layanan telekomunikasi yang berpotensi mengalami customer churn.
3. Menerapkan hyperparameter tuning serta menganalisis perubahan performa masing-masing algoritma dalam mendeteksi pelanggan yang berpotensi berhenti berlangganan.
4. Membandingkan performa ketiga algoritma berdasarkan metrik evaluasi yang digunakan serta menentukan model yang paling sesuai untuk mendukung identifikasi risiko customer churn dengan mempertimbangkan ketidakseimbangan kelas pada dataset.
5. Mengimplementasikan model Machine Learning terpilih ke dalam prototipe aplikasi prediksi customer churn berbasis Streamlit yang dapat digunakan sebagai pendukung analisis risiko dan penentuan prioritas retensi pelanggan layanan telekomunikasi.

RM1 dijawab secara deskriptif pada BAB II F.2; RM2–4 di BAB IV; RM5 di BAB V; BAB VI merangkum kelimanya. RM3 wajib memiliki baseline sebelum tuning dan perbandingan pada fold dan kondisi yang adil. Jangan hanya melaporkan hasil tuned. Tujuan bisnis bersifat dukungan analisis dan prioritas retensi, bukan jaminan penurunan churn atau penghematan biaya nyata.

### Batasan
Dataset contoh perusahaan telekomunikasi fiktif, tidak ada timestamp yang cukup untuk memastikan urutan fitur dan kejadian churn, tidak ada horizon prediksi prospektif atau validasi eksternal. Churn pada data mengacu pada pelanggan yang telah meninggalkan layanan pada periode yang dijelaskan sumber; jangan menyamakan dengan probabilitas berhenti 30 hari ke depan. Tidak ada bukti semua prediktor tercatat sebelum churn. Tidak ada integrasi database operasional, pengumpulan pelanggan nyata, sistem real-time, atau klaim hubungan sebab-akibat. Variabel sensitif demografis (gender, SeniorCitizen) perlu dibahas sebagai keterbatasan generalisasi/fairness, bukan bukti diskriminasi atau dasar kebijakan otomatis. Perbedaan profil, kelas minoritas, redundansi fitur, EDA berbasis data latih, dan tidak adanya kalibrasi/validasi temporal harus dinyatakan.

## 2. Pedoman dosen yang relevan

Sumber primer: Nurfidah Dwitiyanti, M.Si. (2026), *Modul Machine Learning*, Unindra Press, cetakan I Agustus 2026; berkas `Modul Machine Learning (160826).pdf`. Sumber kedua `Pertemuan_15_Mini_Project_15.pdf` (25 slide). Halaman modul adalah nomor tercetak; cocokkan di PDF bila viewer berbeda.

| Materi | Penerapan |
|---|---|
| Bab 2 (hlm. 16–20) CRISP-DM dan split | Rancangan eksperimen dan pemisahan data |
| Bab 3.1–3.5, 3.9 (hlm. 22–26) | Missing value, IQR, imbalance; metode menyesuaikan data |
| Bab 4.1–4.3 (hlm. 29–30) | Feature construction dan selection |
| Bab 4.4–4.5 (hlm. 30–31) | ColumnTransformer, Pipeline; fit hanya pada train |
| Bab 4.6 (hlm. 31) | Korelasi/redundansi; tidak wajib menghapus fitur |
| Bab 4.8, 4.10 (hlm. 32 dst.) | Studi kasus dan praktikum encoding/scaling |
| Bab 5, 7, 8, 9 | Decision Tree, metrik/CV, SVM, Random Forest |
| Bab 14.1–14.3 (hlm. 89–90) | End-to-end, komparasi, tuning |
| Bab 14.4–14.5 (hlm. 90–91) | Serialisasi pipeline, aplikasi lokal dan opsi hosting |
| Bab 14.6 (hlm. 91) | Enam bagian laporan (lihat REPORT_GUIDELINES.md) |
| Bab 14.7, 14.16 (hlm. 91, 94) | Presentasi dan tugas proyek |
| Bab 14.9–14.15 (hlm. 92–94) | Contoh pembobotan, split, search, evaluasi, app |

Modul 14.16: dataset publik disetujui dosen, EDA, preprocessing termasuk missing/outlier/imbalance bila relevan, feature engineering, minimal tiga algoritma dari Bab 5–14, GridSearchCV/RandomizedSearchCV, evaluasi metrik relevan, justifikasi model, Streamlit/Flask, laporan menurut struktur modul, presentasi 10–15 menit. Contoh loan default, KNN imputer, SMOTE, RF/GB/SVM, `n_iter=4`, pembobotan 70:30 adalah ilustrasi, bukan ketentuan wajib. Jangan menyalin angka performa contoh dosen menjadi hasil proyek.

Pertemuan 15: slide 6 preprocessing di pipeline (imputer train-only, scaling SVM, SMOTE hanya train bila digunakan, urutan/nama fitur konsisten), slide 7 split/CV/metrik/budget sama, slide 15 TRAIN→CV→REFIT→TEST sekali setelah keputusan final, slide 17 serialisasi, slide 19 validasi input/arti skor/batas penggunaan, slide 20 contoh search n_iter=10, slide 22 pemantauan drift/bias, slide 23 struktur laporan, slide 24 rubrik, slide 25 tugas/demo. Rubrik: Business dan Data 20%, Model dan Tuning 30%, Evaluasi dan Interpretasi 25%, Deployment 15%, Laporan dan Presentasi 10%. Tidak ada kewajiban nilai akurasi minimum, hosting publik atau jumlah halaman yang ditentukan pada bagian tugas ini. GitHub merupakan kebutuhan proyek pengguna.

## 3. Dataset, identitas, dan struktur

Gunakan file asli `Telco-Customer-Churn.csv` dari IBM, **bukan** `Customer Churn.csv` lain. Ukuran 970457 byte (947,71 KiB). SHA-256:
`16320c9c1ec72448db59aa0a26a0b95401046bef5d02fd3aeb906448e3055e91`

- Repo IBM: https://github.com/IBM/telco-customer-churn-on-icp4d
- CSV: https://github.com/IBM/telco-customer-churn-on-icp4d/blob/master/data/Telco-Customer-Churn.csv
- Raw: https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv
- Kaggle: https://www.kaggle.com/datasets/blastchar/telco-customer-churn (nama alternatif WA_Fn-UseC_-Telco-Customer-Churn.csv; jangan substitusi tanpa hash).
- IBM docs: https://www.ibm.com/docs/en/cognos-analytics/12.1.x?topic=samples-telco-customer-churn

Tidak mengklaim dataset nyata. Izin redistribusi CSV belum dipastikan; jangan menyertakan data mentah pada repo publik sebelum jelas. Lisensi kode repo tidak otomatis mencakup data.

7043 baris × 21 atribut. `customerID` unik, hanya identitas/integritas, tidak masuk model. `Churn` target: No=0 (non-churn), Yes=1 (churn). 19 kandidat fitur, urutan mentah wajib seperti berikut (persis kapitalisasi):

```python
candidate_features = [
    'gender', 'SeniorCitizen', 'Partner', 'Dependents', 'tenure',
    'PhoneService', 'MultipleLines', 'InternetService', 'OnlineSecurity',
    'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV',
    'StreamingMovies', 'Contract', 'PaperlessBilling', 'PaymentMethod',
    'MonthlyCharges', 'TotalCharges'
]
```

Kelompok numerik (sesuai makna, bukan dtype mentah): `tenure`, `MonthlyCharges`, `TotalCharges`. Kategorikal: 16 sisanya termasuk `SeniorCitizen`. Kategori sah sesuai `ALLOWED_CATEGORIES` pada `telco_validation.py`:

| Fitur | Kategori (kode asli) | Jumlah |
|---|---|---:|
| gender | Female, Male | 2 |
| SeniorCitizen | 0, 1 (integer) | 2 |
| Partner | No, Yes | 2 |
| Dependents | No, Yes | 2 |
| PhoneService | No, Yes | 2 |
| MultipleLines | No, Yes, No phone service | 3 |
| InternetService | DSL, Fiber optic, No | 3 |
| OnlineSecurity | No, Yes, No internet service | 3 |
| OnlineBackup | No, Yes, No internet service | 3 |
| DeviceProtection | No, Yes, No internet service | 3 |
| TechSupport | No, Yes, No internet service | 3 |
| StreamingTV | No, Yes, No internet service | 3 |
| StreamingMovies | No, Yes, No internet service | 3 |
| Contract | Month-to-month, One year, Two year | 3 |
| PaperlessBilling | No, Yes | 2 |
| PaymentMethod | Bank transfer (automatic), Credit card (automatic), Electronic check, Mailed check | 4 |

`No` berbeda dari `No internet service` atau `No phone service`; jangan disatukan. Angka kategori biner bukan fitur kontinu.

## 4. Konfigurasi eksperimen terkunci

| Parameter | Nilai |
|---|---|
| RANDOM_STATE | 42 |
| TEST_SIZE | 0.20 |
| CV_FOLDS | 5 |
| N_ITER_SEARCH | 10 (Code Cell 5; jangan ganti diam-diam) |
| SCORING_METRIC | `f1` (kelas positif=1) |
| Split | train_test_split, stratify=y, shuffle=True |
| Cross-validation | StratifiedKFold(n_splits=5, shuffle=True, random_state=42); gunakan indeks fold identik |
| Algoritma | DecisionTreeClassifier, RandomForestClassifier, SVC |
| Optimasi | RandomizedSearchCV, 10 kandidat per search yang sebanding |
| Metrik utama | F1-score kelas positif |
| Metrik tambahan | accuracy, precision, recall, ROC-AUC, average precision (AP), confusion matrix |
| Imbalance | class_weight ∈ {None, 'balanced'}; tidak ada resampling utama |
| Skenario | A: 19 fitur asli; B: 24 fitur (asli + lima tambahan), keduanya sebelum encoding |
| Scaling | StandardScaler untuk numerik pada SVM; passthrough numerik untuk DT/RF |
| Komputasi | CPU; jangan membeli GPU/hosting tanpa izin |

`df_raw`, `df`, `X`, `y`, `X_train`, `X_test`, `y_train`, `y_test` tetap sesuai CSV dan split; `df` tidak diubah permanen. `X_train` mentah 5634×19, `X_test` mentah 1409×19. Simpan `results/split_indices.csv` (row_index, customerID, subset, subset_order) dan `results/split_metadata.json`. Verifikasi `preparation_split_hash` terhadap hash berkas; gunakan manifest lama, jangan membuat split berbeda. 4139 non-churn + 1495 churn pada train; 1035 + 374 pada test. Total 5174 + 1869; proporsi train 26,5353%, test 26,5436%, selisih sekitar 0,0083 poin persentase. Tidak ada overlap ID/indeks. Ada 12 profil mentah yang sama di dua subset, mencakup 14 train dan 13 test; keterbatasan independensi. Jangan menghapus, menggabungkan atau memindah observasi setelah split. Opsional: sensitivitas StratifiedGroupKFold pada train saja dengan kelompok profil, apabila disetujui; jangan mengganti evaluasi utama.

### Anti-leakage (sangat penting)
- Audit kualitas awal seluruh dataset untuk deskripsi, tetapi EDA hubungan target/pembentukan fitur menggunakan train; test tidak digunakan untuk memilih fitur, algoritma, parameter, threshold. Fitur disusun dengan melihat EDA seluruh train, jadi CV merupakan alat pemilihan dan dapat optimistis terhadap keputusan tersebut; holdout terpisah tetap diperlukan.
- Semua transformasi yang mempelajari statistik (median, kategori encoder, mean/variance scaler, class_weight pada estimator, metode sampling bila ada) dilakukan di dalam pipeline pada training fold. Jangan fit pada train+test. Jangan memasukkan `train_clean_demo`, `train_engineered_demo` atau matriks encoder demo yang sudah di-fit penuh sebagai input CV. `feature_analysis_df` berisi Churn, dilarang untuk model.
- Gunakan pipeline baru/clone untuk setiap fold dan model. Jangan fit ulang encoder pada validasi, test, atau aplikasi. Nama dan urutan kolom konsisten.
- Metrik AP bukan luas trapezoidal PR-AUC. Gunakan `average_precision_score`; ROC-AUC dan AP memakai skor/probabilitas kelas positif, bukan label prediksi biner. Untuk SVC dapat menggunakan decision_function untuk ranking; jika probabilitas diperlukan di app, putuskan pendekatan train-only sebelum test. Jangan menamai skor sebagai probabilitas terkalibrasi tanpa bukti. F1, precision, recall berdasarkan prediksi kelas pada threshold yang ditetapkan sebelum test. `zero_division=0` dapat dipakai secara konsisten, dokumentasikan.
- Final test satu evaluasi terencana setelah semua keputusan terkunci. Untuk tabel perbandingan, laporkan CV seluruh kandidat; bila melaporkan holdout semua tiga finalis, tentukan ketiganya dan pemenang dari CV terlebih dahulu dan evaluasi sekali dalam satu batch tanpa pemilihan ulang. Jangan tune ulang berdasarkan test. Test merupakan estimasi akhir internal, bukan validasi eksternal.

## 5. Tiga modul yang sudah berhasil dibangun

Sumber literal modul terdapat pada Code Cell 44 (`preprocessing_module_code`), 50 (`validation_module_code`), 55 (`feature_module_code`). Ketiganya tersimpan di root. Hash isi UTF-8 LF literal (hash fisik Windows bisa berbeda karena newline; verifikasi isi teks dan metadata di lingkungan eksekusi):

| Modul | SHA-256 literal UTF-8 LF |
|---|---|
| telco_preprocessing.py | 2be7ef8cf66cf145c7f2e6a3af5f56b9ccb0af83e3e7cc7ecf8beaea4f1ff2ac |
| telco_validation.py | b603f8d3c21aec270e8b07964745bb5e240dcfbe5ec19ea727ad4b03e3d3f634 |
| telco_features.py | 7146620c3b0b229821ca120e3ccfc7d951f8841d2417283b49d3714d592c2ca1 |

Jangan edit langsung atau append ke file tersebut: sel pembuat modul membandingkan isi file dan akan menolak jika berbeda. Bila modul hilang, ekstrak literal via AST (tanpa eksekusi) atau jalankan sel pembuat pada salinan kerja; gunakan newline yang konsisten dan pastikan hash terhadap metadata. Buat modul baru untuk fungsi lanjutan (misalnya `telco_pipeline.py`, nama usulan belum terkunci).

### 5.1 TotalChargesCleaner

`TotalChargesCleaner(TransformerMixin, BaseEstimator)` pada `telco_preprocessing.py` menyediakan `_parse`, `fit`, `transform`, `get_feature_names_out`. Memerlukan DataFrame dengan `tenure`, `TotalCharges`; kolom unik, skema urutan sama seperti fit. Tenure bilangan bulat nonnegatif berhingga. Kenali string kosong/spasi dan missing sejati. Konversi biaya numerik; tolak nonnumeric yang bukan missing, negatif dan tak hingga. Pertahankan nilai valid. Jika missing dan tenure=0, isi 0. Jika missing dan tenure>0, gunakan median dari TotalCharges valid pada pelanggan tenure positif di training fold (`fallback_median_`). Tidak memakai y. Median demo seluruh train 1398.125, jangan hardcode. Imputasi nol adalah asumsi kontekstual, bukan fakta penagihan. Tidak mengubah input asli. Menghasilkan DataFrame dengan TotalCharges float64.

### 5.2 TelcoDataValidator

`telco_validation.py`: `NUMERIC_COLUMNS`, `INTERNET_ADDONS`, `ALLOWED_CATEGORIES`, `_check_schema`, `quality_rule_masks`, `charge_context_flags`, `TelcoDataValidator`. Tepat 19 fitur mentah tanpa ID/target; urutan sama saat fit/transform. 26 aturan wajib = 3 numerik + 16 kategori + 1 hubungan telepon + 6 hubungan internet. Tenure integer nonnegatif dan dapat direpresentasikan int64, biaya numerik nonnegatif berhingga, SeniorCitizen 0/1. Normalisasi tenure/SeniorCitizen int64, biaya float64. Jika PhoneService=No ↔ MultipleLines=No phone service. Jika InternetService=No ↔ keenam add-on bernilai No internet service. Jika ada layanan utama, add-on terkait Yes/No. Tolak kategori tidak dikenal dan missing lain. Tidak memakai y, tidak menghapus baris. Dua pemeriksaan lunak: tenure=0 & TotalCharges>0; tenure>0 & TotalCharges=0. Fungsi `charge_context_flags` menandai, kelas validator sendiri tidak menolak/mengeluarkan warning otomatis untuk kasus tersebut. Aplikasi bisa menampilkan peringatan tanpa mengubah skor. Tidak menetapkan TotalCharges=tenure×MonthlyCharges sebagai hukum, tidak menggunakan min/max data atau IQR sebagai batas mutlak. Tidak membatasi tenure pada 72.

### 5.3 TelcoFeatureEngineer

`telco_features.py` mengimpor `INTERNET_ADDONS`, `quality_rule_masks` dari modul validasi. `TelcoFeatureEngineer(enabled=True/False)` memeriksa validitas dan urutan, menyimpan skema pada fit, tidak belajar dari y. False mengembalikan salinan 19 fitur; True menambahkan lima fitur dalam urutan berikut, mempertahankan fitur asli:

| Fitur | Definisi | Kelompok |
|---|---|---|
| TenureGroup | 0–12 → `0-12`; 13–24 → `13-24`; 25–48 → `25-48`; ≥49 → `49+` | kategorikal |
| HasAutoPayment | 1 untuk Bank transfer (automatic) atau Credit card (automatic), selain itu 0 | kategorikal biner int64 |
| HasInternet | 1 untuk DSL/Fiber optic, 0 untuk No | kategorikal biner int64 |
| TotalServices | indikator PhoneService=Yes + HasInternet + jumlah enam add-on bernilai Yes (total 8 komponen, bukan MultipleLines) | numerik diskrit int64, teoritis 0–8 |
| AverageMonthlySpending | TotalCharges/tenure untuk tenure>0; penanda 0 untuk tenure=0, `np.divide(..., where=tenure>0, out=zeros)` | numerik kontinu float64 |

`49+` bukan `49-72`: kompatibel dengan tenure lebih besar. Nilai AMS=0 pada tenure nol adalah sentinel, bukan biaya aktual nol. Pada analisis historis antar target, keluarkan delapan tenure nol hanya dari statistik tersebut, bukan dari model. FE deterministik bukan informasi eksternal baru. Korelasi AMS–MonthlyCharges 0.9946; jangan hapus sekarang, evaluasi dua skenario dengan CV. Ambang |r|≥0.80 eksploratif, bukan kriteria wajib seleksi.

Skenario A: 3 numerik, 16 kategorikal. B: 5 numerik, 19 kategorikal. `original_numerical_features`, `original_categorical_features`, `engineered_numerical_features`, `engineered_categorical_features` sudah ada di Cell 54. `new_feature_names`, `new_categorical_features`, `new_numerical_features` juga tersedia. Gunakan urutan list notebook, bukan set tak terurut.

## 6. Rancangan kelanjutan yang harus dilaksanakan

### Step 3.5 — Transformasi Fitur Kategorikal (mulai Cell 61)

Prioritas berikutnya. Baca kembali Bab 4.4–4.5, 4.8 dan implementasi Python Bab 4.10. Jelaskan perbedaan LabelEncoder (target; tidak cocok untuk banyak fitur nominal), OrdinalEncoder (urutan bermakna), OneHotEncoder (kategori nominal tanpa jarak/urutan buatan). Pilih OHE untuk 16/19 fitur kategorikal termasuk SeniorCitizen, HasAutoPayment, HasInternet dan TenureGroup agar representasi konsisten dengan rancangan. TenureGroup memang memiliki urutan, tetapi OHE dipilih untuk komparasi dan tidak mengasumsikan jarak antar kelompok yang sama. Pertahankan `tenure` asli.

Usulan konfigurasi yang harus ditetapkan, diuji dan dicatat: `OneHotEncoder(categories='auto', drop=None, handle_unknown='ignore', sparse_output=False, dtype=np.float64)` pada sklearn 1.6.1. Dense kecil untuk ukuran ini; jika ingin sparse, jelaskan dampaknya dan kompatibilitas. `drop=None` untuk mempertahankan semua kategori; potensi redundansi dummy biner dibahas, bukan alasan memaksa drop-first untuk model ini. `handle_unknown='ignore'` hanya pertahanan tambahan: validator sebelum encoder tetap menolak kategori mentah tidak dikenal. Jangan menyatakan aplikasi menerima kategori asing. Jika kategori valid menurut skema tidak muncul pada satu training fold, encoder yang dipelajari dari fold mungkin menghasilkan all-zero untuk kategori tersebut; dokumentasikan. Jangan fit encoder pada seluruh data sebelum CV atau menetapkan kategori berdasarkan test.

Langkah kerja yang diusulkan (jumlah sel baru fleksibel; mulai 61, nomor markdown 3.5, CSV 46, Tabel 3.19):
1. Assert `checks_step_34` lulus; inventaris kategori per skenario, cocokkan daftar dan jumlah kategori train; penetapan konfigurasi encoder dan alasan metodologis.
2. Buat dua encoder demo terpisah, fit hanya pada `train_original_demo[original_categorical_features]` dan `train_engineered_demo[engineered_categorical_features]`; transform, simpan nama kolom `get_feature_names_out`, periksa baris dan nilai 0/1, tidak ada missing/nonfinite, tiap blok kategori sum=1 pada train. Pertahankan urutan/indeks saat membentuk DataFrame demonstrasi; jangan gabungkan target.
3. Hitung dimensi harapan dari inventaris, bukan hardcode sebagai pengganti pengujian: A 16 kategorikal → 43 kolom indikator + 3 numerik = 46 kolom; B 19 → 51 indikator + 5 numerik = 56 kolom. Angka ini perkiraan untuk fit pada seluruh train, bukan jaminan semua fold. Jika aktual berbeda, selidiki; jangan mengubah hasil supaya cocok.
4. Uji contoh kategori nominal (Contract, PaymentMethod), kategori biner, `No internet service`, TenureGroup `49+`, nama/urutan, kategori tak dikenal pada encoder yang diuji terisolasi, penolakan kategori tak dikenal di validator terpadu. Uji clone dan serialisasi seperlunya. Gunakan data sintetis; jangan sentuh test untuk aturan.
5. Siapkan factory encoder/ColumnTransformer yang akan di-fit dalam pipeline (belum classifier) atau simpan konfigurasi; hindari menyimpan objek demo sebagai preprocessor final. Simpan CSV inventaris, pemetaan nama kolom, ringkasan dimensi, hasil uji, JSON metadata dan assertion akhir `checks_step_35`. Nama file/nomor sel setelah 61 ditetapkan berdasarkan implementasi aktual.
6. Tulis BAB III D.4 dengan angka aktual, tabel mulai 3.19, tanpa grafik tambahan bila tidak diperlukan. Catat penggunaan OHE dan keterbatasan serta pencegahan leakage. Step 3.5 selesai bila kode + hasil + laporan konsisten.

### Step 3.6 — Transformasi Fitur Numerik

Numerik A = tiga fitur, B = lima. Bandingkan alasan SVM peka skala vs tree split relatif tidak bergantung skala. StandardScaler fit hanya training fold pada SVM, numerik passthrough pada DT/RF. Jangan scaling indikator OHE sebagai kebijakan default. Demo mean/std (StandardScaler ddof=0, bukan pandas ddof=1), zero variance, finite, nama kolom, inverse_transform bila relevan. Gunakan raw pipeline untuk CV. Tulis D.5. Jangan mengambil min/max data sebagai batas input.

### Step 3.7 — Ketidakseimbangan kelas

Bandingkan None vs balanced sebagai hyperparameter yang sesuai masing-masing estimator; tanpa resampling pada rancangan utama (sesuai preparation_plan.json). Hitung bobot formula n/(k*n_c) berdasarkan training fold (demo seluruh train untuk ilustrasi saja). Jelaskan mengapa accuracy saja menyesatkan, pentingnya recall/precision/F1/AP. DummyClassifier sebagai baseline sederhana pembanding tambahan, bukan pengganti tiga algoritma utama. Jangan menggunakan SMOTE biasa setelah OHE yang mencampur kategori; jika strategi sampling tambahan diusulkan, minta persetujuan dan pakai pipeline imblearn/SMOTENC sesuai skema train-only; jangan gunakan test. Tulis D.6.

### Step 3.8 — Pembangunan dan pengujian preprocessing pipeline

Gunakan factory untuk dua skenario dan dua kebijakan numerik (tree vs SVM). Rancangan:

```python
Pipeline([
    ('cleaning', TotalChargesCleaner()),
    ('validation', TelcoDataValidator()),
    ('features', TelcoFeatureEngineer(enabled=...)),
    ('preprocessing', ColumnTransformer([
        ('num', StandardScaler() if is_svm else 'passthrough', numeric_cols),
        ('cat', OneHotEncoder(...), categorical_cols)
    ], remainder='drop')),
    # classifier ditambahkan pada Fase 4
])
```

Ini pseudocode, bukan kode yang sudah diuji. Gunakan factory importable dan nama step stabil untuk `classifier__...`. Uji kompatibilitas fit/transform/clone, skema, output finite, dimensi, no leakage dengan fold sintetis, serialisasi di proses baru bila memungkinkan, dan input aplikasi 19 mentah. Simpan metadata/manifest; pipeline demo tidak boleh menjadi model final. Tulis D.7; Gambar 3.3 opsional untuk alur pipeline jika memang bermanfaat.

### Step 3.9 — Finalisasi Data Preparation

Audit seluruh tahapan, hasil, metadata/hash, skema, status train/test. Jangan tune atau mengevaluasi test. Tinjau BAB III D, update daftar tabel/gambar sementara. Bekukan konfigurasi untuk Fase 4 dan catat rencana CV/search sebelum melatih.

### Fase 4 — Modeling (belum dikerjakan)

Lakukan baseline tiga algoritma pada dua skenario dengan fold identik, parameter baseline yang terdokumentasi (mis. default yang sesuai dan seed42; class_weight=None), lalu tuning dengan `RandomizedSearchCV` anggaran `N_ITER_SEARCH=10` yang sebanding per search. Rencana operasional yang masih usulan: 6 kombinasi model×skenario, 5-fold baseline per kombinasi, lalu 10 kandidat×5 fold tiap kombinasi dengan ruang parameter wajar, plus refit; ~30 fit baseline + ~300 fit search sebelum refit, bergantung jumlah kombinasi final. Periksa CPU/RAM/waktu dan izin biaya sebelum menjalankan; jangan mengurangi anggaran sebagian model tanpa mencatat dan meminta keputusan. `n_jobs` konservatif sesuai resource. Gunakan `error_score='raise'` pada debug; catat kegagalan produksi, jangan sembunyikan. Simpan split CV atau seed+urutan yang mereproduksi fold, semua `cv_results_`, kandidat, skor per fold, mean/std F1, metrik pendamping, waktu fit/prediksi, parameter terbaik dan versi lingkungan. Usulan ruang pencarian: DT max_depth/min_samples_split/min_samples_leaf/criterion/class_weight; RF n_estimators/max_depth/min_samples_leaf/max_features/class_weight; SVC C/kernel/gamma/class_weight. Tetapkan ruang dan budget sebelum test. Gunakan `probability=True` hanya bila diperlukan dan konsisten dalam protokol; mempertimbangkan overhead. Jangan menampilkan contoh hyperparameter sebagai hasil terbaik.

Bandingkan baseline vs tuned pada skenario dan fold yang sama untuk RM3 (hindari membandingkan baseline A dengan tuned B sebagai efek tuning murni). Bandingkan A vs B untuk manfaat FE, laporkan bila tidak membaik. Seleksi konfigurasi berdasar F1 CV positif dan pertimbangan recall/precision/interpretabilitas/waktu; jangan mengadopsi bobot 70:30 contoh modul tanpa keputusan. Bila F1 hampir sama, dokumentasikan kriteria tie-break sebelum test. Jangan memaksakan model tertentu menang. Pilih threshold sebelum test (default estimator kecuali rancangan train-only disetujui). Tulis BAB III E, F, G dan bagian hasil BAB IV sesuai aktual. Jangan menggunakan skor CV hasil tuning sebagai estimasi unbiased final; jelaskan keterbatasan.

### Fase 5 — Evaluasi (belum dikerjakan)

Bekukan pilihan model/fitur/weight/threshold/parameter dan manifest sebelum test. Refit konfigurasi final pada seluruh X_train/y_train mentah. Evaluasi holdout 1409 pelanggan satu kali terencana setelah seluruh keputusan selesai; simpan prediksi/scores secara privat dan ringkasan hasil. Laporkan accuracy, precision, recall, F1 positif, ROC-AUC, AP, confusion matrix dengan label [0,1] (TN FP FN TP), classification report, kurva ROC dan PR, perbandingan dan error analysis. Pisahkan CV dan test; angka harus dapat direproduksi. Jangan memilih model dari holdout. Gunakan interpretasi fitur yang sesuai (tree impurity importance memiliki bias; permutation importance raw features dapat dihitung pada subset train/validation yang ditetapkan, perhatikan korelasi; jika memakai test untuk deskripsi pasca-final jangan melakukan seleksi lagi). Tidak mengartikan importance sebagai kausalitas. Bahas kesalahan FN/FP dalam konteks retensi tanpa mengarang biaya nyata. Laporan BAB IV menjawab RM2–4.

### Fase 6 — Deployment (belum dikerjakan)

Simpan seluruh pipeline fit final melalui Joblib dan metadata model (nama, konfigurasi, kelas, metrik, hash, versi package, fitur raw, threshold). Jangan menyimpan classifier saja. File usulan `model/best_model.joblib`. Load file terpercaya saja karena joblib/pickle dapat mengeksekusi kode. Uji load pada proses baru yang memiliki tiga modul importable dan versi library cocok. Streamlit `deployment/app.py` menerima 19 fitur mentah sesuai urutan, widget kategori terbatas, aturan hubungan phone/internet, validasi numerik, pesan error jelas, peringatan kewajaran opsional, prediksi dan skor kelas positif yang dijelaskan. Tidak meminta customerID atau Churn. Tidak menyimpan input pribadi. Jelaskan bahwa prototipe edukatif dan skor bukan jaminan churn. Uji valid/invalid, tenure nol dan di atas 72, konsistensi prediksi app vs pipeline, respons dan reproducibility. Lokal dulu: `streamlit run deployment/app.py` dari root proyek; baru deploy cloud dengan izin (opsional modul). BAB V berisi desain, implementasi, pengujian, screenshot aktual dan batasan, tidak mengarang URL.

### Fase 7 — Dokumentasi dan presentasi

Finalisasi BAB VI (temuan terhadap 5 RM, keterbatasan, saran realistis), seluruh daftar, lampiran, final DOCX/PDF, README dan repositori sesuai GITHUB_GUIDELINES.md. PPTX 10–15 menit: masalah bisnis, data & EDA, CRISP-DM, preprocessing, skema eksperimen, baseline/tuned, tabel/kurva model, error analysis, justifikasi pilihan, demo aplikasi, kesimpulan/batasan. Siapkan script pembicara dan langkah demo. Jumlah slide menyesuaikan waktu, bukan ketentuan dosen. Jangan mengirim tugas ke dosen/portal tanpa izin.

## 7. Lokasi dan lingkungan kerja

Google Colab: `/content/drive/MyDrive/Mini-Project-Telco-Customer-Churn` (Cell 2). Notebook `notebooks/Telco_Customer_Churn_Prediction.ipynb`, dataset `dataset/Telco-Customer-Churn.csv`. Folder `model/`, `results/figures/`, `results/tables/`, `results/metrics/`, `deployment/`, `laporan/`, `presentasi/`. Tiga modul di root. Usulan tambahan `referensi/` dan lima dokumen handover di root, arsip privat di luar folder publik.

Lingkungan terekam Code Cell 6: Python 3.13.18, pandas 2.2.3, numpy 2.4.6, matplotlib 3.10.0, seaborn 0.13.2, scikit-learn 1.6.1, joblib 1.6.0. Ini nilai log historis, bukan jaminan versi saat ini atau kombinasi instalasi tersedia. Verifikasi environment asli, dependency compatibility dan simpan versi aktual; jangan diam-diam mengubah versi atau mengarang lockfile. Notebook Cell 1 mount Drive; Cell 2 hardcode jalur Colab. Di Windows/local, buat runner atau salinan notebook khusus eksekusi yang skip mount dan mengarahkan PROJECT_DIR ke salinan kerja; pertahankan isi notebook kanonik jika tidak ada persetujuan migrasi path. Jangan menjalankan semua sel berulang pada folder sinkronisasi aktif tanpa backup: sel 2–60 membuat/memperbarui CSV/JSON/modul. Jika lingkungan berubah, catat perbedaan hasil (khususnya rounding dan dtype); gunakan manifest split tersimpan, bukan pengaturan baru. Saat ekspor final, gunakan runtime Colab yang benar atau dokumentasikan perubahan portabilitas yang disetujui.

Repo: https://github.com/muhammadarroofi125/Machine-Learning-Project ; folder `Tugas Mini Project Machine Learning`. Detail tindakan Git ada di GITHUB_GUIDELINES.md.
