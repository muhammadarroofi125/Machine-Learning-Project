# PROGRESS.md — Checkpoint proyek sampai Step 3.4

**Tanggal handover:** 3 Desember 2026. **Titik resume:** notebook bagian 3.5, Code Cell 61, laporan BAB III D.4, Tabel 3.19, Gambar 3.3 jika diperlukan, CSV 46. Jangan mengulang proyek dari awal.

## 1. Status dan sumber bukti

| Tahap | Status pada saat handover | Bukti |
|---|---|---|
| Fase 1 Business Understanding | Disetujui/dikunci | Persetujuan pengguna dan dosen yang tercatat dalam riwayat |
| Fase 2 Data Understanding (Step 2.1–2.9) | Disetujui/dikunci | Notebook, V2, tiga revisi kecil dikonfirmasi pengguna |
| Step 3.1 Rancangan pengolahan | Disetujui/dikunci | Cell 40–42, 13/13 dan 15/15; pengguna menyetujui A/B BAB III dan G3.1 |
| Step 3.2 Pembersihan/missing | Disetujui/dikunci | Cell 43–47, 6/6 tes, 16/16 akhir; revisi Q3 T3.8 dikonfirmasi |
| Step 3.3 Duplikasi/outlier/konsistensi | Disetujui/dikunci | Cell 48–53, 32/32 tes, 16/16 akhir; dua angka T3.10 dikonfirmasi |
| Step 3.4 Feature Engineering | Terverifikasi, siap dikunci | Cell 54–60, 12/12 tes, 18/18 akhir; enam tabel draf sesuai; pengguna meminta beralih ke Full Agent sebelum menekan persetujuan khusus D.3 |
| Step 3.5–3.9 | Belum dikerjakan | Rencana pada PROJECT_CONTEXT.md |
| Fase 4 Modeling | Belum | Belum ada classifier dilatih atau tuning |
| Fase 5 Evaluation | Belum | Test belum digunakan untuk evaluasi model |
| Fase 6 Deployment | Belum | Belum ada pipeline model akhir/app berjalan |
| Fase 7 Dokumentasi/presentasi/GitHub | Belum | Belum ada perubahan repo terkonfirmasi |

Fase 3: 4 dari 9 step telah dikerjakan dan terverifikasi (44,4%); 3 dari 9 secara eksplisit dikunci sebelum permintaan Full Agent. Pengguna meminta melanjutkan dari 3.5; gunakan prompt persetujuan AGENTS.md untuk penguncian administratif D.3 setelah audit. Jangan mengubah hasil 3.4 tanpa alasan. Tidak perlu mengulang langkah persetujuan per step selanjutnya setelah persetujuan umum.

**Pemeriksaan saat pembuatan paket ini:** notebook 122 cell (60 code, 62 markdown), tidak ada error tersimpan; seluruh code cell memiliki keluaran. SHA-256 CSV dihitung ulang. Isi modul kuliah terkait, Word V1, PDF V2 dan output notebook dibaca. Pengujian ulang Code Cell 2–60 pada direktori sementara dilaporkan berhasil pada turn verifikasi Step 3.4 sebelumnya; tidak dijalankan ulang khusus untuk pembuatan ZIP ini. Tidak ada akses langsung ke Drive pengguna atau GitHub dalam pembuatan paket ini. Laporan terbaru D.3 belum tersedia dalam DOCX yang diperiksa, sehingga format dan isi terbarunya perlu audit.

### Manifest sumber yang tersedia saat handover

Hash ini untuk snapshot, bukan alasan menolak dokumen terbaru yang memang telah berubah. Notebook dan CSV adalah snapshot basis; verifikasi jika berbeda. PDF V2 mendahului revisi akhir BAB I dan BAB II yang dikonfirmasi pengguna.

| Berkas | Byte | SHA-256 |
|---|---:|---|
| Telco-Customer-Churn.csv | 970457 | `16320c9c1ec72448db59aa0a26a0b95401046bef5d02fd3aeb906448e3055e91` |
| Telco_Customer_Churn_Prediction.ipynb | 2497204 | `807bb9d899dece8e7b18540e4312e1a7cb322f3997582adc25ef9543b4fca190` |
| Modul Machine Learning (160826).pdf | 3135513 | `f1c01d7f20a3690acea81249de7cda46db63741d1c573bde3c939078d913f479` |
| Pertemuan_15_Mini_Project_15.pdf | 448147 | `fea0cf4568f32b972425a30cf8e7a75e3865a33058ea8163d4f8fe44a81aa239` |
| Laporan_Mini_Project_V1.docx (arsip) | 2800013 | `d48f029a015388f2d06c8f46e4e8eee53a9145462ef09dded092282831934ffc` |
| Laporan_Mini_Project_V2.pdf (arsip) | 1403708 | `c256373d5000b9590907015e8bc0024da97a7fac7504baa68ed5428f43fa8716` |

Paket ini hanya memuat lima dokumen Markdown. File sumber tidak disalin ke ZIP; pengguna harus menyediakan di folder kerja. Gambar 3.1 sebelumnya sudah dibuat dan pengguna mengonfirmasi pemasangannya. `Customer Churn.csv` lain bukan dataset yang dipakai.

## 2. Peta notebook dan verifikasi

Nomor Code Cell berdasarkan urutan kode dalam notebook, bukan execution_count. Markdown menggunakan 2.x/3.x. Pertahankan isi dan urutan sebelumnya.

| Sel kode | Kegiatan | Status/bukti |
|---|---|---|
| 1–7 | Mount Drive, direktori, hash CSV, library, konfigurasi, environment, kesiapan | Selesai; Cell 5 seed42, test0.20, CV5, n_iter10, f1 |
| 8–16 | Load data, dimensi, dtype, kelompok fitur, statistik, distribusi target, penyimpanan | Step 2.4: 13/13 |
| 17–23 | Missing, duplikasi, IQR, konsistensi dan ringkasan kualitas | Step 2.5: 21/21 |
| 24–29 | Split prediktor/target, stratified split, distribusi, overlap profil, manifest | Step 2.6: 23/23 |
| 30–39 | EDA train-only: persiapan, numerik, kategorikal, demografi, layanan, kontrak/pembayaran, numerik-target, korelasi, multivariat, simpan | Step 2.7: 20/20 |
| Markdown setelah 39 | 2.11 Interpretasi Hasil EDA; Step 2.8, Step 2.9 finalisasi laporan | Tidak ada code baru |
| 40 | 3.1.1 Kesiapan Data Preparation | 13/13 |
| 41 | 3.1.2 Inventarisasi fitur | 19 fitur; 8 missing TotalCharges train |
| 42 | 3.1.3 Rancangan dan metadata | 15/15, STATUS: STEP 3.1 BERHASIL |
| 43 | 3.2.1 Audit missing train | 8 spasi, semua tenure=0 |
| 44 | 3.2.2 TotalChargesCleaner | Modul dibuat/diimpor |
| 45 | 3.2.3 Demo imputasi | 5634×19, missing 0 |
| 46 | 3.2.4 Uji transformasi | 6/6 |
| 47 | 3.2.5 Simpan dan verifikasi | 16/16, STATUS: STEP 3.2 BERHASIL |
| 48 | 3.3.1 Duplikasi setelah imputasi | Semua jumlah sama |
| 49 | 3.3.2 IQR | 0 outlier univariat |
| 50 | 3.3.3 TelcoDataValidator | Modul dibuat/diimpor |
| 51 | 3.3.4 Validasi kualitas | 26/26 aturan, 16/16 kelompok kategori |
| 52 | 3.3.5 Pengujian dan integrasi | 32/32 |
| 53 | 3.3.6 Simpan dan verifikasi | 16/16, STATUS: STEP 3.3 BERHASIL |
| 54 | 3.4.1 Definisi fitur dan skenario | A 19; B 24 |
| 55 | 3.4.2 TelcoFeatureEngineer | Modul dibuat/diimpor |
| 56 | 3.4.3 Pembentukan/distribusi | Tidak ada missing/nonfinite |
| 57 | 3.4.4 Analisis fitur-target | 4 kelompok + AMS kelas target |
| 58 | 3.4.5 Redundansi | 4 pasang abs(r) ≥0.80 |
| 59 | 3.4.6 Uji dan integrasi tiga komponen | 12/12 |
| 60 | 3.4.7 Simpan dan verifikasi | 18/18, STATUS: STEP 3.4 BERHASIL |
| 61 dst. | 3.5 Transformasi Fitur Kategorikal | Belum ada; jumlah sel baru tidak dipatok |

### Variabel penting yang telah tersedia

- Setup: `PROJECT_DIR`, `DATA_DIR`, `DATA_PATH`, `NOTEBOOK_DIR`, `MODEL_DIR`, `RESULT_DIR`, `FIGURE_DIR`, `TABLE_DIR`, `METRIC_DIR`, `DEPLOYMENT_DIR`, `REPORT_DIR`, `PRESENTATION_DIR`, `EXPECTED_SHA256`, `RANDOM_STATE`, `TEST_SIZE`, `CV_FOLDS`, `N_ITER_SEARCH`, `SCORING_METRIC`, `TARGET_COLUMN`, `ID_COLUMN`, `TARGET_MAPPING`.
- Data: `df_raw`, `df`, `X`, `y`, `X_train`, `X_test`, `y_train`, `y_test`, `train_indices`, `test_indices`, `candidate_features`, `numerical_features`, `categorical_features`, `SPLIT_INDEX_PATH`, `SPLIT_METADATA_PATH`, `split_metadata`.
- EDA: `eda_df` salinan train; `eda_numeric_stats`, `eda_category_distribution`, `eda_demographic`, `eda_services`, `eda_subscription`, `eda_numeric_target`, `eda_tenure_group`, `eda_correlation`, `eda_multivariate`. EDA TotalCharges dikonversi sementara, bukan mengganti df asli.
- Step 3.1: `prep_train`, `prep_numerical_features`, `prep_categorical_features`, `preparation_split_hash`, `preparation_feature_inventory`, `engineered_feature_candidates`, `preparation_plan`, `checks_step_31`.
- Step 3.2: `PREPROCESSING_MODULE_PATH`, `TotalChargesCleaner`, `totalcharges_cleaner`, `demo_cleaner`, `cleaning_train_raw`, `train_clean_demo`, `missing_value_metadata`, `MISSING_VALUE_METADATA_PATH`, `synthetic_checks`, `checks_step_32`.
- Step 3.3: `VALIDATION_MODULE_PATH`, `TelcoDataValidator`, `quality_rule_masks`, `charge_context_flags`, `ALLOWED_CATEGORIES`, `INTERNET_ADDONS`, `quality_train_input`, `train_quality_demo`, `quality_demo_pipeline`, `quality_metadata`, `QUALITY_METADATA_PATH`, `quality_test_results`, `checks_step_33`.
- Step 3.4: `FEATURE_MODULE_PATH`, `TelcoFeatureEngineer`, `feature_train_input`, `new_feature_names`, `new_categorical_features`, `new_numerical_features`, `original_numerical_features`, `original_categorical_features`, `engineered_numerical_features`, `engineered_categorical_features`, `train_original_demo`, `train_engineered_demo`, `feature_analysis_df` (mengandung target; dilarang model), `feature_demo_pipeline`, `feature_definition`, `feature_scenario_summary`, `feature_numeric_statistics`, `feature_churn_summary`, `feature_spending_by_target`, `feature_correlation_matrix`, `high_feature_correlations`, `feature_redundancy_checks`, `feature_test_results`, `feature_metadata`, `FEATURE_METADATA_PATH`, `checks_step_34`.

Tidak perlu mendefinisikan ulang variabel terkunci dengan nama berbeda. Muat ulang notebook pada salinan kerja bila runtime hilang. Periksa bahwa `checks_step_34` tersedia dan lulus sebelum menambah Step 3.5.

## 3. Hasil data understanding (acuan BAB II)

Dataset awal 7043×21; 18 object, 2 int64, 1 float64. 19 fitur; 5174 non-churn (73,46%) dan 1869 churn (26,54%), rasio 2,77. 7043 ID unik, 0 duplikasi persis semua atribut, 22 kelebihan baris tanpa ID termasuk target, 40 kelebihan baris tanpa ID+target, 33 kelompok profil berulang mencakup 73 observasi, 18 kelompok target berbeda mencakup 42. TotalCharges 11 spasi, semuanya tenure=0/non-churn; 7032 valid numerik; tidak ada pelanggaran kategori, numerik negatif/tak hingga atau hubungan layanan pada data asli. IQR univariat seluruh dataset 0 outlier. TotalCharges awal object karena spasi.

| Statistik seluruh dataset | tenure | MonthlyCharges | TotalCharges valid |
|---|---:|---:|---:|
| Mean | 32.37 | 64.76 | 2283.30 |
| Std | 24.56 | 30.09 | 2266.77 |
| Min | 0 | 18.25 | 18.80 |
| Q1 | 9 | 35.50 | 401.45 |
| Median | 29 | 70.35 | 1397.48 |
| Q3 | 55 | 89.85 | 3794.7375 |
| Max | 72 | 118.75 | 8684.80 |

Split: train 5634 (79,99%), test 1409 (20,01%). Jumlah kelas dan overlap pada PROJECT_CONTEXT.md. Train EDA (sebelum imputasi; TotalCharges 5626 valid): tenure mean 32.485, std 24.569, Q1 9, median 29, Q3 55, skew .237; MonthlyCharges mean 64.930, std 30.138, Q1 35.6625, median 70.5, Q3 90, skew -.224; TotalCharges mean 2302.604, std 2279.173, Q1 407.275, median 1398.125, Q3 3838.6125, skew .948. Rounding pada notebook mengikuti pandas; jangan menukar angka full vs train.

### EDA data latih: jumlah pelanggan / churn / tingkat churn

| Kelompok | Total | Churn | % churn |
|---|---:|---:|---:|
| Female | 2801 | 746 | 26.63 |
| Male | 2833 | 749 | 26.44 |
| SeniorCitizen=0 | 4714 | 1117 | 23.70 |
| SeniorCitizen=1 | 920 | 378 | 41.09 |
| Partner=No | 2905 | 952 | 32.77 |
| Partner=Yes | 2729 | 543 | 19.90 |
| Dependents=No | 3955 | 1240 | 31.35 |
| Dependents=Yes | 1679 | 255 | 15.19 |
| PhoneService=No | 559 | 135 | 24.15 |
| PhoneService=Yes | 5075 | 1360 | 26.80 |
| MultipleLines=No | 2685 | 672 | 25.03 |
| MultipleLines=No phone service | 559 | 135 | 24.15 |
| MultipleLines=Yes | 2390 | 688 | 28.79 |
| InternetService=DSL | 1937 | 362 | 18.69 |
| InternetService=Fiber optic | 2483 | 1045 | 42.09 |
| InternetService=No | 1214 | 88 | 7.25 |
| OnlineSecurity=No | 2797 | 1173 | 41.94 |
| OnlineSecurity=Yes | 1623 | 234 | 14.42 |
| OnlineBackup=No | 2442 | 980 | 40.13 |
| OnlineBackup=Yes | 1978 | 427 | 21.59 |
| DeviceProtection=No | 2472 | 963 | 38.96 |
| DeviceProtection=Yes | 1948 | 444 | 22.79 |
| TechSupport=No | 2771 | 1157 | 41.75 |
| TechSupport=Yes | 1649 | 250 | 15.16 |
| StreamingTV=No | 2226 | 737 | 33.11 |
| StreamingTV=Yes | 2194 | 670 | 30.54 |
| StreamingMovies=No | 2217 | 745 | 33.60 |
| StreamingMovies=Yes | 2203 | 662 | 30.05 |
| Contract=Month-to-month | 3102 | 1326 | 42.75 |
| Contract=One year | 1173 | 130 | 11.08 |
| Contract=Two year | 1359 | 39 | 2.87 |
| PaperlessBilling=No | 2303 | 369 | 16.02 |
| PaperlessBilling=Yes | 3331 | 1126 | 33.80 |
| PaymentMethod=Electronic check | 1891 | 865 | 45.74 |
| PaymentMethod=Mailed check | 1286 | 248 | 19.28 |
| PaymentMethod=Bank transfer (automatic) | 1244 | 201 | 16.16 |
| PaymentMethod=Credit card (automatic) | 1213 | 181 | 14.92 |

Masing-masing enam add-on mempunyai kelompok `No internet service` 1214 / 88 / 7,25%, terpisah dari `No`. Kontrak bulanan mencakup 88,70% dari 1495 churn. Nonotomatis 3177/1113/35,03%; otomatis 2457/382/15,55%; selisih 19,49 poin persentase berdasarkan angka tak dibulatkan. Interpretasi tidak kausal.

| Statistik train menurut target | Non-Churn | Churn |
|---|---:|---:|
| tenure mean | 37.59 | 18.36 |
| tenure median | 38 | 10 |
| tenure std | 24.14 | 19.74 |
| MonthlyCharges mean | 61.34 | 74.86 |
| MonthlyCharges median | 64.40 | 79.95 |
| MonthlyCharges std | 31.14 | 24.60 |
| TotalCharges mean | 2569.69 | 1564.59 |
| TotalCharges median | 1691.90 | 740.30 |
| TotalCharges std | 2342.74 | 1908.84 |
| TotalCharges valid | 4131 | 1495 |

Tenure kelompok EDA 0–12: 1737/822/47,32%; 13–24: 818/234/28,61%; 25–48: 1290/261/20,23%; 49–72: 1789/178/9,95%. 54,98% churn berada pada 0–12. Boxplot per kelas dapat menunjukkan outlier (20 tenure dan 84 TotalCharges di kelas churn) meski IQR univariat seluruh train nol; jangan menganggap kontradiksi. Korelasi train sebelum imputasi: tenure–MonthlyCharges .257, tenure–TotalCharges .829, MonthlyCharges–TotalCharges .654; korelasi dengan target berturut-turut -.346, .198, -.195 (angka pembulatan laporan).

| Contract × InternetService | Total | Churn | % |
|---|---:|---:|---:|
| Month-to-month × DSL | 973 | 309 | 31.76 |
| Month-to-month × Fiber optic | 1707 | 940 | 55.07 |
| Month-to-month × No | 422 | 77 | 18.25 |
| One year × DSL | 452 | 43 | 9.51 |
| One year × Fiber optic | 436 | 81 | 18.58 |
| One year × No | 285 | 6 | 2.11 |
| Two year × DSL | 512 | 10 | 1.95 |
| Two year × Fiber optic | 340 | 24 | 7.06 |
| Two year × No | 507 | 5 | 0.99 |

Monthly × Fiber optic mencakup 30,30% train dan 62,88% churn. Prioritas konseptual retensi: kelompok tenure singkat, kontrak bulanan, pembayaran nonotomatis/electronic check, fiber optic, pengguna internet tanpa keamanan/dukungan teknis. Bukan bukti efektivitas tindakan. Fase 2 sudah menjawab RM1 secara deskriptif. Rekomendasi berdasarkan EDA harus dibedakan dari hasil feature importance model.

## 4. Hasil terverifikasi Step 3.1–3.3

### Step 3.1

5.634×19, 3 numerik dan 16 kategorikal. Missing TotalCharges 8 (0,1420%), seluruhnya tenure nol. Rancangan 2 skenario, cleaning, validator, FE, OHE, scaling hanya SVM, class_weight None/balanced, pipeline train-only. Cell 40 13/13; Cell 42 15/15. Hasil disimpan CSV 29 dan preparation_plan.json. BAB III A/B dikunci, C tetap dipertahankan.

### Step 3.2

8 indeks train dengan missing: 6670, 4380, 3826, 488, 1082, 1340, 6754, 3331. Semuanya spasi dan tenure=0, diimputasi 0. 0 missing lain. Median cadangan 1398.125 (tidak digunakan pada delapan baris). TotalCharges object → float64. 5634 observasi dan 19 fitur, tanpa penghapusan; fitur lainnya tidak berubah. Tabel 3.7: valid 5626→5634; missing 8→0; nol 0→8; proporsi missing 0,1420%→0%.

| Statistik TotalCharges | Sebelum | Sesudah |
|---|---:|---:|
| count | 5626 | 5634 |
| mean | 2302.604 | 2299.335 |
| std | 2279.173 | 2279.204 |
| min | 18.850 | 0.000 |
| Q1 | 407.275 | 402.975 |
| median | 1398.125 | 1394.925 |
| Q3 | **3838.612** | 3835.825 |
| max | 8684.800 | 8684.800 |

Q3 laporan 3.838,612 sudah dikoreksi dan disetujui (jangan ganti 3.838,613). Uji sintetis median 200, nilai valid dipertahankan, missing tenure nol→0, missing positif→200, abc/inf/-1 ditolak, clone/joblib berhasil. 6/6 dan 16/16. Tabel 3.6–3.8, CSV 30–32, missing_value_metadata.json, telco_preprocessing.py.

### Step 3.3

| Audit duplikasi train | Sebelum | Sesudah |
|---|---:|---:|
| Observasi | 5634 | 5634 |
| Duplikasi ID | 0 | 0 |
| Kelebihan fitur+target identik | 15 | 15 |
| Kelebihan profil fitur identik | 26 | 26 |
| Kelompok profil identik | 22 | 22 |
| Observasi di kelompok identik | 48 | 48 |
| Kelompok target berbeda | 11 | 11 |
| Observasi dalam kelompok target berbeda | 26 | 26 |

| IQR setelah imputasi (Tabel 3.10 final) | IQR | Bawah | Atas | Outlier |
|---|---:|---:|---:|---:|
| tenure | 46.0000 | -60.0000 | 124.0000 | 0 |
| MonthlyCharges | 54.3375 | **-45.8437** | **171.5062** | 0 |
| TotalCharges | 3432.8500 | -4746.3000 | 8985.1000 | 0 |

Batas MonthlyCharges versi aktual notebook `.round(4)` telah dikoreksi pengguna (jangan gunakan -45,8438 dan 171,5063). Tidak menghapus observasi atau clipping/log transform otomatis; IQR hanya deskriptif. Rentang aktual tenure 0–72; MonthlyCharges 18.40–118.75; TotalCharges 0–8684.80. Bukan batas aplikasi. Validasi 26 aturan wajib, 16 kelompok kategori cocok, 0 pelanggaran/observasi invalid, dua soft flags 0, tidak ada missing, 5634×19. `train_quality_demo.equals(train_clean_demo)` True. 32/32 tes komponen: 6 valid, 20 penolakan, 3 skema, 3 integrasi/serialisasi. 16/16 akhir. Tabel 3.9–3.12, CSV 33–38, data_quality_metadata.json, telco_validation.py.

## 5. Hasil terverifikasi Step 3.4 (Cell 54–60)

Skenario A 5634×19 (3 numerik/16 kategori); B 5634×24 (5 numerik/19 kategori). Tidak ada missing atau nilai numerik tak hingga pada fitur baru. Seluruh fitur asli, indeks dan jumlah baris dipertahankan. TenureGroup dtype object; HasAutoPayment, HasInternet, TotalServices int64; AverageMonthlySpending float64. 8 tenure nol mendapat sentinel nol. Formula dan aturan di PROJECT_CONTEXT.md.

### Tabel 3.14 — distribusi dan tingkat churn fitur tambahan

| Atribut | Nilai | Total | Churn | % churn (2 desimal) |
|---|---|---:|---:|---:|
| TenureGroup | 0-12 | 1737 | 822 | 47.32 |
| TenureGroup | 13-24 | 818 | 234 | 28.61 |
| TenureGroup | 25-48 | 1290 | 261 | 20.23 |
| TenureGroup | 49+ | 1789 | 178 | 9.95 |
| HasAutoPayment | 0 | 3177 | 1113 | 35.03 |
| HasAutoPayment | 1 | 2457 | 382 | 15.55 |
| HasInternet | 0 | 1214 | 88 | 7.25 |
| HasInternet | 1 | 4420 | 1407 | 31.83 |
| TotalServices | 1 | 1277 | 115 | 9.01 |
| TotalServices | 2 | 573 | 290 | 50.61 |
| TotalServices | 3 | 790 | 346 | 43.80 |
| TotalServices | 4 | 838 | 293 | 34.96 |
| TotalServices | 5 | 842 | 233 | 27.67 |
| TotalServices | 6 | 676 | 153 | 22.63 |
| TotalServices | 7 | 425 | 54 | 12.71 |
| TotalServices | 8 | 213 | 11 | 5.16 |

Setiap kelompok atribut total 5634, churn 1495. Jumlah layanan tidak sepenuhnya monoton: 1 layanan 9,01%, puncak 2 layanan 50,61%, turun hingga 8 layanan 5,16%. Tidak mengklaim cross-sell menurunkan churn.

### Tabel 3.15 — statistik numerik baru (4 desimal aktual)

| Statistik | TotalServices | AverageMonthlySpending |
|---|---:|---:|
| count | 5634 | 5634 |
| mean | 3.7433 | 64.8787 |
| std | 2.1060 | 30.3019 |
| min | 1.0000 | 0.0000 |
| Q1 | 2.0000 | 35.7875 |
| median | 4.0000 | 70.5797 |
| Q3 | 5.0000 | 90.4644 |
| max | 8.0000 | 121.4000 |

AMS mean mencakup sentinel nol; bukan rata-rata historis aktual semua pelanggan. TotalServices rentang teoritis 0–8, teramati 1–8.

### Tabel 3.16 — AMS per target (tenure positif saja)

| Statistik | Non-Churn | Churn |
|---|---:|---:|
| n | 4131 | 1495 |
| mean | 61.3928 | 74.8581 |
| median | 64.0000 | 79.7742 |

Selisih mean angka tampilan 13.4653; 8 tenure nol hanya dikeluarkan dari statistik ini, bukan pemodelan.

### Tabel 3.17 — korelasi numerik setelah FE

| | tenure | MonthlyCharges | TotalCharges | TotalServices | AverageMonthlySpending |
|---|---:|---:|---:|---:|---:|
| tenure | 1.0000 | .2567 | .8297 | .4506 | .2576 |
| MonthlyCharges | .2567 | 1.0000 | .6541 | .8232 | .9946 |
| TotalCharges | .8297 | .6541 | 1.0000 | .7457 | .6540 |
| TotalServices | .4506 | .8232 | .7457 | 1.0000 | .8182 |
| AverageMonthlySpending | .2576 | .9946 | .6540 | .8182 | 1.0000 |

4 pasangan |r|≥.80: MonthlyCharges–AMS .9946, tenure–TotalCharges .8297, MonthlyCharges–TotalServices .8232, TotalServices–AMS .8182. Deterministik HasAutoPayment dari PaymentMethod dan HasInternet dari InternetService terkonfirmasi. Semua 24 kandidat dipertahankan, manfaat diuji di CV. Korelasi tinggi dapat menyebabkan importance tersebar (RF/DT) atau perubahan bobot efektif pada jarak/kernel SVM; belum merupakan hasil performa.

### Tabel 3.18 — uji komponen

| Kelompok tes | Berhasil/total |
|---|---:|
| Ketepatan lima fitur | 5/5 |
| Integritas data, skenario, nama/urutan | 3/3 |
| Penolakan masukan invalid | 2/2 |
| Integrasi pipeline dan serialisasi | 2/2 |
| Total | 12/12 |

Uji tenure 0,12,13,24,25,48,49,72,80; 49+ menangani >72. Empat metode bayar terpetakan; DSL/Fiber/No tepat; TotalServices 0 dan 8 valid; AMS 0 saat tenure nol meskipun contoh biaya 25; rasio 50 pada 8 contoh tenure positif; input tidak diubah; enabled=False identik; salah skema/urutan dan tenure negatif ditolak; integrasi tiga modul dari X_train mentah identik dengan train_engineered_demo; Joblib round-trip identik. Tidak ada model klasifikasi dalam pipeline demo.

### Cell 60 — output penutup aktual

```
Pemeriksaan berhasil: 18 / 18
Jumlah observasi: 5634
Jumlah fitur skenario A: 19
Jumlah fitur skenario B: 24
Jumlah fitur tambahan: 5
Jumlah missing fitur baru: 0
Jumlah tabel baru: 7
STATUS: STEP 3.4 BERHASIL
Feature engineering selesai.
Data siap memasuki transformasi fitur kategorikal.
```

18 indikator: Step 3.3 lulus; dimensi A/B; indeks; fitur asli; nama/urutan tambahan; kelompok fitur; missing/nonfinite; kategori; rentang services; AMS; distribusi target; tes komponen; data latih/dataset; test tidak berubah; split; tiga modul; tabel/metadata. Semua lulus berdasarkan output. Step 3.4 tidak memerlukan revisi angka pada Tabel 3.13–3.18 menurut verifikasi terdahulu. Kedua rumus dan tabel perlu dicek keberadaannya di DOCX terbaru.

## 6. Inventaris keluaran kumulatif

45 tabel CSV hasil praktikum (tidak termasuk split_indices.csv) dan 12 grafik praktikum, tiga modul Python. Gambar 3.1 metodologi merupakan aset laporan tambahan, bukan bagian dari 12 grafik notebook. Folder model dan metrics belum berisi hasil model final.

### results/tables/

| Berkas CSV | Code Cell sumber |
|---|---:|
| `01_daftar_atribut.csv` | 15 |
| `02_struktur_dataset.csv` | 15 |
| `03_distribusi_tipe_data.csv` | 15 |
| `04_pengelompokan_fitur.csv` | 15 |
| `05_statistik_numerik.csv` | 15 |
| `06_statistik_kategorikal.csv` | 15 |
| `07_distribusi_kategori.csv` | 15 |
| `08_distribusi_target.csv` | 15 |
| `09_pemeriksaan_missing_value.csv` | 22 |
| `10_detail_missing_totalcharges.csv` | 22 |
| `11_pemeriksaan_duplikasi.csv` | 22 |
| `12_kelompok_profil_berulang.csv` | 22 |
| `13_pemeriksaan_outlier_iqr.csv` | 22 |
| `14_validasi_kategori.csv` | 22 |
| `15_validasi_numerik.csv` | 22 |
| `16_konsistensi_antaratribut.csv` | 22 |
| `17_ringkasan_kualitas_data.csv` | 22 |
| `18_distribusi_kelas_train_test.csv` | 28 |
| `19_pemeriksaan_overlap_profil.csv` | 28 |
| `20_eda_statistik_numerik.csv` | 39 |
| `21_eda_distribusi_kategorikal.csv` | 39 |
| `22_eda_churn_demografi.csv` | 39 |
| `23_eda_churn_layanan.csv` | 39 |
| `24_eda_churn_kontrak_pembayaran.csv` | 39 |
| `25_eda_numerik_terhadap_churn.csv` | 39 |
| `26_eda_churn_kelompok_tenure.csv` | 39 |
| `27_eda_korelasi_pearson.csv` | 39 |
| `28_eda_multivariat.csv` | 39 |
| `29_inventarisasi_fitur_preparation.csv` | 42 |
| `30_perbandingan_missing_value.csv` | 47 |
| `31_detail_imputasi_totalcharges.csv` | 47 |
| `32_statistik_totalcharges_cleaning.csv` | 47 |
| `33_duplikasi_setelah_imputasi.csv` | 53 |
| `34_iqr_setelah_imputasi.csv` | 53 |
| `35_rentang_numerik_validasi.csv` | 53 |
| `36_hasil_aturan_validasi.csv` | 53 |
| `37_pemeriksaan_kewajaran_biaya.csv` | 53 |
| `38_pengujian_komponen_validasi.csv` | 53 |
| `39_definisi_fitur_tambahan.csv` | 60 |
| `40_perbandingan_skenario_fitur.csv` | 60 |
| `41_statistik_fitur_tambahan.csv` | 60 |
| `42_analisis_churn_fitur_tambahan.csv` | 60 |
| `43_average_monthly_spending_target.csv` | 60 |
| `44_korelasi_fitur_numerik.csv` | 60 |
| `45_pengujian_feature_engineering.csv` | 60 |

### results/figures/

| Berkas PNG | Code Cell sumber |
|---|---:|
| `01_distribusi_target.png` | 14 |
| `02_boxplot_numerik.png` | 20 |
| `03_distribusi_kelas_train_test.png` | 26 |
| `04_distribusi_fitur_numerik.png` | 31 |
| `05_distribusi_fitur_kategorikal.png` | 32 |
| `06_churn_demografi.png` | 33 |
| `07_churn_layanan.png` | 34 |
| `08_churn_kontrak_pembayaran.png` | 35 |
| `09_fitur_numerik_terhadap_churn.png` | 36 |
| `10_churn_kelompok_tenure.png` | 36 |
| `11_heatmap_korelasi.png` | 37 |
| `12_churn_kontrak_internet.png` | 38 |

### results/ (manifest dan metadata)

| Berkas | Code Cell sumber |
|---|---:|
| `environment.json` | 6 |
| `split_indices.csv` | 28 |
| `split_metadata.json` | 28 |
| `preparation_plan.json` | 42 |
| `missing_value_metadata.json` | 47 |
| `data_quality_metadata.json` | 53 |
| `feature_engineering_metadata.json` | 60 |

`preparation_plan.json` berstatus rancangan awal dan memuat fallback imputasi yang dulu belum final; metadata Step 3.2–3.4 merupakan rincian final untuk komponen masing-masing. Jangan menganggap perbedaan status `planned` vs `demonstrated_on_training_data` sebagai kegagalan. Simpan metadata baru pada tahap berikutnya, pertahankan jejak historis.

## 7. Checklist resume Step 3.5

- [ ] Audit folder dan sumber primer; konfirmasi akses dan anggaran.
- [ ] Temukan DOCX aktual hingga D.3 dan dua rumus; cek revisi V2, 3.2, 3.3.
- [ ] Persetujuan umum pengguna untuk kelanjutan, penguncian Step 3.4, serta pembuatan salinan kerja.
- [ ] Verifikasi notebook, CSV, tiga modul, manifest, hasil; buat backup privat.
- [ ] Mulai section 3.5 / Cell 61, OHE dua skenario, uji aktual, simpan hasil dari CSV 46.
- [ ] Perbarui BAB III D.4 dari Tabel 3.19; gunakan Gambar 3.3 hanya bila diperlukan.
- [ ] Tambahkan checkpoint baru dengan status verifikasi dan log; lanjut 3.6–3.9 sesuai izin.

### Template checkpoint berikutnya (isi setelah eksekusi nyata)

| Aspek | Isi |
|---|---|
| Tanggal/sesi | (aktual) |
| Step dan rentang code/markdown | (aktual) |
| Sumber dan environment | (versi/hash) |
| File ditambah/diubah | (path relatif + hash) |
| Hasil uji | (jumlah lulus/total; error dan perbaikan) |
| Temuan dan keputusan | (angka, alasan, status usulan/terkunci) |
| Integritas raw data dan split | (bukti) |
| Status test | (belum digunakan untuk seleksi; evaluasi hanya pada Fase 5) |
| Bagian laporan, tabel, gambar | (nomor + file sumber) |
| Layout DOCX/PDF | (terverifikasi/belum dan sebab) |
| Git/biaya/izin | (aksi aktual, status) |
| Titik resume | (nomor cell, tahap) |

Jangan mengisi checklist atau status sukses sebelum benar-benar melakukan pekerjaan.

## Checkpoint final — 4 Desember 2026

Dikerjakan atas instruksi pengguna untuk menyelesaikan seluruh proyek dan meninjau hasil di akhir. Status teknis terverifikasi; peninjauan pengguna masih terbuka. Bagian sebelumnya adalah arsip handover sebelum pekerjaan final.

| Tahap | Keluaran aktual dan pemeriksaan |
|---|---|
| 3.5, Cell 61 | Inventaris, pemetaan, dimensi dan pengujian CSV 46–49; 43/43 pemeriksaan lulus. A: 43 indikator + 3 numerik. B: 51 + 5. |
| 3.6, Cell 62 | Standardisasi numerik khusus SVM, inversi dan varians nol teruji; CSV 50. |
| 3.7, Cell 63 | Bobot kelas ilustratif 0,6806 dan 1,8843, tanpa resampling; CSV 51. |
| 3.8–3.9, Cell 64–65 | Empat kombinasi prapemrosesan lulus; validasi input, kloning, serialisasi, median train-only, integritas data dan split terperiksa. CSV 52. |
| Fase 4, Cell 66–69 | Lima fold sama, 30 fit baseline tiga algoritma, 5 fit Dummy, 300 fit pencarian. Enam berkas search_*.csv mencakup parameter, 5 skor fold tiap metrik dan rerata/SD; baseline_folds.csv serta cv_summary.csv. Pilihan dibekukan sebelum test. |
| Fase 5, Cell 70–71 | Satu batch evaluasi pemenang RF A (140 pohon, max_depth 9, min_samples_leaf 5, max_features sqrt, balanced). F1 CV 0,6349; F1 uji 0,6295; presisi 0,5323; sensitivitas 0,7701; ROC-AUC 0,8423; AP 0,6521. TN 782, FP 253, FN 86, TP 288. Grafik 13–15, klasifikasi, skor privat, dan importance_raw.csv. |
| Fase 6, Cell 72–73 | Model dan metadata dimuat pada proses terpisah. 9/9 kasus sintetis lulus. Streamlit lokal diuji di Chromium dengan kelas dan skor sesuai pipeline (0,847), penolakan nilai alfabetis, dan tab perbandingan. Gambar 16–17 adalah tangkapan layar aktual. |
| Fase 7 | DOCX/PDF final 6 BAB, daftar pustaka 6 entri, daftar tabel/gambar, dan lampiran. Dua rumus menjadi persamaan Word. Rujukan Tabel 3.4 dan penanggalan kata pengantar diperbarui. Presentasi 10 slide dengan catatan dan demo. README dan peluncur Windows disediakan; peluncur Windows tidak dieksekusi pada host Linux. |

Lingkungan final Python 3.12.16; versi pustaka pada results/metrics/protocol.json. Sel lama menyimpan keluaran Colab historis. Cell 2–60 juga berhasil dijalankan ulang pada salinan sementara dengan mount digantikan jalur lokal. Penambahan sel dan eksperimen dijalankan pada Linux dengan Python, bukan sesi Colab milik pengguna. Model hanya dijalankan lokal; tidak ada push ke GitHub, unggah ke Google Drive, deployment publik atau pengiriman ke kampus.

Sidik SHA-256 berkas penyerahan:

- notebooks/Telco_Customer_Churn_Prediction.ipynb: f7c9682d2698d0058e203a2a164df90255114c2334fc0fc9930be2adf4ab41b0
- dataset/Telco-Customer-Churn.csv: 16320c9c1ec72448db59aa0a26a0b95401046bef5d02fd3aeb906448e3055e91
- results/split_indices.csv: 8588bc3b2116ccfb8f27848611f17fae2387556f027497e630ea8d9aec514c6e
- model/best_model.joblib: c085f77d08b05023fb0cadcabf62d73d40a8a863c515bfeb9f20a1451bf945a2
- laporan/Laporan_Telco_Final.docx: f635ee4e86321b3cef8b3aec09fb6e67d829533b7d981ca08d1c614979837597
- laporan/Laporan_Telco_Final.pdf: 579afb4c12ff58c7230ece4034dff5483e410666fa9fd9bc3394e92163109a2e
- presentasi/Presentasi_Telco_Final.pptx: c64d18c986e92820feb8486083e2f0e3ce05a832237866e220f417ca89cec123
