# REPORT_GUIDELINES.md — Pedoman laporan ilmiah dan presentasi

**Versi:** 3 Desember 2026 | **Resume:** BAB III D.4 Transformasi Fitur Kategorikal, Tabel 3.19, Gambar 3.3 jika diperlukan.

## 1. Prinsip penulisan dan sumber

Tulisan bahasa Indonesia ilmiah yang natural, jelas, runut, sesuai tingkat mahasiswa Teknik Informatika semester 7. Gunakan parafrase yang akurat dari modul dosen dan sumber ilmiah relevan; jangan menyalin modul secara panjang atau menulis klaim generik tanpa konteks. Jangan mengarang referensi, angka, hasil eksperimen, sumber gambar, bukti persetujuan atau penjelasan kausal. Setiap metode memiliki dasar, alasan pemilihan, langkah implementasi, hasil pemeriksaan yang relevan, dan keterbatasan. Utamakan Dwitiyanti (2026); jika materi tidak mencakup hal teknis, gunakan dokumentasi/library atau jurnal tepercaya yang benar-benar diperiksa, bedakan sumber dan rancangan sendiri.

**Seluruh istilah/frasa berbahasa Inggris dicetak miring** pada naskah laporan sesuai permintaan pengguna, termasuk dalam judul subbab, paragraf, tabel, dan caption jika relevan. Nama atribut asli (*TotalCharges*, *Churn*, *tenure*, *MonthlyCharges*, *TenureGroup*, dst.) dipertahankan kapitalisasinya. Jangan menerjemahkan literal kategori sehingga berbeda dari kode. Nama file, identifier, sitasi, rumus dan singkatan teknis diperlakukan konsisten dengan template; tidak perlu membuat seluruh paragraf miring. Dalam DOCX gunakan italic run nyata, bukan asterisk Markdown. Contoh: *feature engineering*, *one-hot encoding*, *data leakage*, *pipeline*, *cross-validation*, *Decision Tree*, *Random Forest*, *Support Vector Machine*, *churn*, *accuracy*, *precision*, *recall*, *F1-score*, *average precision*. ROC-AUC dan AP tetap jelas definisinya. Dalam daftar pustaka gunakan format APA, bukan menerapkan italic bahasa Inggris secara membabi buta.

Satu judul proyek terkunci: **Komparasi Algoritma Decision Tree, Random Forest, dan Support Vector Machine untuk Prediksi Customer Churn pada Layanan Telekomunikasi Berbasis Streamlit**. Pertahankan judul, rumusan masalah, tujuan dan batasan proyek (lihat PROJECT_CONTEXT.md). Jangan mengubah BAB I/II atau D.1/D.2 tanpa persetujuan. Pengaturan nomor halaman dan daftar isi boleh diperbarui untuk mencerminkan penambahan isi, tanpa mengubah substansi yang dikunci.

## 2. Struktur yang diwajibkan modul

Bab 14.6 modul, hlm. 91, dan slide 23 Pertemuan 15 mengarahkan enam bagian berikut. Gunakan format BAB pada template mahasiswa. Bagian laporan bukan nama folder dan bukan penomoran fase.

| BAB | Judul | Isi |
|---|---|---|
| I | PENDAHULUAN | Latar belakang, masalah bisnis, tujuan, manfaat, batasan |
| II | TINJAUAN DATA | Sumber dataset, atribut, karakteristik, kualitas, EDA, interpretasi |
| III | METODOLOGI | Metodologi, lingkungan, split, preprocessing, algoritma, tuning, evaluasi |
| IV | HASIL DAN PEMBAHASAN | Baseline, tuning, komparasi, metrik, justifikasi, interpretasi, error analysis |
| V | DEPLOYMENT | Rancangan aplikasi, pipeline tersimpan, penggunaan, screenshot nyata, pengujian |
| VI | KESIMPULAN | Temuan menjawab RM, keterbatasan, saran lanjutan |

Bagian awal laporan mengikuti template (sampul, Kata Pengantar, daftar isi, daftar tabel, daftar gambar); daftar pustaka dan lampiran setelah isi utama. Jangan menambah BAB Tinjauan Pustaka terpisah yang tidak diminta dengan menggeser struktur yang dikunci. Landasan teori algoritma dapat ditulis di BAB III E. Rincian subbab IV–VI belum final; bentuk berdasarkan hasil aktual, bukan mengisi performa fiktif. Pertahankan struktur yang sudah digunakan.

### Peta BAB I dan II (terkunci)

BAB I: A. Latar Belakang; B. Rumusan Masalah Bisnis; C. Tujuan Proyek; D. Manfaat Proyek; E. Batasan Masalah Proyek (12 butir).

BAB II: A. Sumber dan Identitas Dataset; B. Deskripsi Fitur dan Target; C. Karakteristik Dataset; D. Pemeriksaan Kualitas Data; E. *Exploratory Data Analysis* (EDA); F. Interpretasi Hasil EDA. F.2 menjawab RM1 secara eksplisit; F.6 mencatat keterbatasan termasuk demografi. Tidak perlu menambahkan ulang isi BAB II pada BAB III; rujuk seperlunya.

### Peta BAB III

A. Metodologi Pelaksanaan Proyek (CRISP-DM enam fase; Gambar 3.1).
B. Lingkungan dan Konfigurasi Eksperimen.
C. Pembagian Data Latih dan Data Uji, dengan empat subbagian: 1. Pemisahan Variabel Prediktor dan Target; 2. Strategi Pembagian Data; 3. Pemeriksaan Kesamaan Profil Pelanggan; 4. Penggunaan Data Latih dan Data Uji. Gambar 3.2 distribusi kelas train/test.
D. Pengolahan Data (*Data Preparation*):

| Nomor | Subbagian | Status |
|---|---|---|
| D.1 | Pembersihan Data dan Penanganan Nilai Kosong | Dikunci; T3.6–3.8 |
| D.2 | Penanganan Duplikasi, *Outlier*, dan Konsistensi Data | Dikunci; T3.9–3.12 |
| D.3 | Pengembangan Fitur (*Feature Engineering*) | Terverifikasi; siap dikunci, T3.13–3.18 dan 2 rumus |
| D.4 | Transformasi Fitur Kategorikal | Berikutnya Step 3.5 |
| D.5 | Transformasi Fitur Numerik | Step 3.6 |
| D.6 | Penanganan Ketidakseimbangan Kelas | Step 3.7 |
| D.7 | Pembangunan *Preprocessing Pipeline* | Step 3.8, finalisasi Step 3.9 |

E. Algoritma *Machine Learning* — DT, RF, SVM, cara kerja, parameter, kekuatan/keterbatasan sesuai modul dan relevansi data. F. Strategi Pelatihan dan Optimasi Model — baseline, dua skenario, folds, search, ruang parameter/budget, refit, pencegahan leakage. G. Metode Evaluasi dan Pemilihan Model — definisi metrik, kelas positif, alasan F1, skor ranking, kebijakan final test dan pemilihan CV. E–G merupakan struktur lanjutan yang telah direncanakan; isi belum dikerjakan. Jangan menulis hasil terbaik di metode sebelum eksperimen selesai.

D.1: a. Pemilihan Strategi Penanganan Nilai Kosong; b. Konversi Tipe Data dan Aturan Imputasi; c. Implementasi Komponen Pembersihan Data; d. Pengujian Komponen dan Pencegahan Kebocoran Data.
D.2: a. Penanganan Duplikasi Data; b. Penanganan *Outlier*; c. Validasi Tipe Data dan Konsistensi Antaratribut; d. Implementasi dan Pengujian Komponen Validasi.
D.3: a. Penentuan Kandidat Pengembangan Fitur; b. Aturan Pembentukan Fitur (1–5 setiap fitur); c. Implementasi Komponen Pengembangan Fitur; d. Analisis Distribusi dan Karakteristik Fitur Tambahan; e. Pemeriksaan Redundansi Fitur; f. Pengujian Komponen dan Integrasi *Pipeline*.

## 3. Format Word — pertahankan template aktual

Bukti lama: V1 DOCX memiliki enam section A4 (21 × 29,7 cm), margin atas/kiri 4 cm, bawah/kanan 3 cm; style Normal Times New Roman 12 pt, beberapa paragraf isi menggunakan spasi 2.0, indent baris pertama 1,27 cm pada paragraf lanjutan. Style bawaan heading dapat berbeda dari format run yang terlihat (V1 Heading 1/2 didefinisikan Calibri), sehingga jangan mengatur ulang global style hanya berdasar nama style. Gunakan contoh paragraf aktual di DOCX terbaru untuk menyalin style, run properties, indent, alignment, spacing, numbering, tabel/caption dan section. Jangan mengarang ketentuan kampus yang tidak terdapat pada sumber. V2 PDF 80 halaman fisik, bukan DOCX terbaru. Paginasi V2 berubah setelah D.1–D.3 dimasukkan; jangan memasang nomor halaman V2 sebagai nomor final.

- Simpan salinan kerja `.docx` dan cadangan asli; jangan membangun ulang seluruh dokumen dari teks jika file template masih ada. Preserve section break, header/footer, nomor Romawi/Arab yang digunakan, gambar, sampul, tabel, daftar isi dan referensi silang. Pastikan perubahan hanya di bagian yang dibutuhkan.
- Hirarki subbab A/B/C/D, 1/2/3, a/b/c, 1)/2) mengikuti yang sudah digunakan. Jangan ubah menjadi sistem 3.4.1 di laporan hanya karena notebook memakai nomor tersebut. Nomor tabel/fig mengikuti BAB (Tabel 3.19, Gambar 3.3), bukan nomor CSV atau cell. Gunakan caption dan sumber dengan format template.
- Tabel: judul di atas, sumber di bawah; gunakan `Sumber: Dokumen Pribadi (2026).` untuk hasil sendiri (tahun mengikuti konteks data/proyek). Grafik: caption dan sumber di bawah. Jangan memberi sumber pribadi untuk gambar yang disalin langsung dari sumber eksternal; cantumkan sumber asli. Gambar 3.1 merupakan diagram sendiri yang diadaptasi dari Dwitiyanti (2026).
- Gunakan desimal koma dan pemisah ribuan titik pada laporan: 5.634, 0,1420%, 0,9946; notebook/CSV mengikuti format mesin. Jangan mengubah nilai dengan pembulatan berulang; hitung dari angka penuh. Cocokkan angka tabel dengan output notebook yang dipilih, terutama perbedaan rounding `.round()` yang sudah disetujui. Tampilkan jumlah dan persentase dengan denominator jelas; bedakan persen dari poin persentase. Untuk statistik deskriptif terapkan presisi sesuai tabel sebelumnya (2–4 desimal sesuai kebutuhan).
- Tabel panjang: ulangi header di halaman berikutnya, cegah baris terpotong bila memungkinkan, jaga nama fitur utuh, jangan mengecilkan font secara berlebihan; cek tidak ada caption orphan. Grafik PNG aktual 300 dpi dari notebook, jaga aspek rasio, ukuran sesuai lebar area teks, *In Line with Text*, posisikan tengah; Gambar 3.1 disarankan 12–13 cm dan pastikan muat pada halaman. Gunakan persamaan Word (OMML) untuk rumus bila tersedia, bukan screenshot rumus buram.
- Referensi tabel/gambar pada paragraf harus sesuai nomor. Cek field Word/TOC, refresh daftar isi, daftar tabel, daftar gambar serta nomor halaman saat finalisasi. Jika memakai pengeditan langsung XML, jangan merusak field, hyperlink dan style. Render DOCX ke PDF/Word preview dan tinjau halaman terdampak; tidak cukup hanya ekstraksi teks. Jika tidak dapat render, laporkan dan minta pemeriksaan layout pengguna, jangan mengklaim sudah cocok.
- Gunakan grafik baru jika menambah informasi; tidak perlu mengulang grafik yang sudah ada dalam BAB II. Grafik interaktif yang pernah tampil di chat bukan file grafik praktikum dan tidak otomatis masuk laporan. Jangan menciptakan gambar tanpa data aktual.

## 4. Revisi yang telah disetujui, jangan dikembalikan

### V2 (BAB I, II, Fase 2)
1. BAB I E.8 (halaman lama 11) mengganti PR-AUC dengan *average precision* (AP) dan menetapkan F1 kelas positif sebagai utama. Naskah final: “Evaluasi performa model dilakukan menggunakan metrik klasifikasi yang meliputi *accuracy*, *precision*, *recall*, *F1-score*, ROC-AUC, dan *average precision* (AP), serta analisis *confusion matrix*. Pemilihan model menggunakan *F1-score* pada kelas positif sebagai metrik utama dengan mempertimbangkan kemampuan model dalam mendeteksi kelas minoritas dan kesesuaian dengan kebutuhan permasalahan bisnis.”
2. Tabel 2.26 baris 6 dan 7: “Pengguna internet tanpa *OnlineSecurity*” dan “Pengguna internet tanpa *TechSupport*” (bukan seluruh pelanggan tanpa layanan; `No internet service` terpisah). Angka tetap.
3. Gambar 2.7 dan 2.10 tambah `(2026)` pada keterangan sumber. Pengguna telah mengonfirmasi ketiganya selesai dan mengunci BAB I, II.

V2 sebelumnya sudah memperbaiki Kata Pengantar (mata kuliah, bukan gelar), menambahkan URL IBM/Kaggle, posisi paragraf boxplot, jawaban RM1, keterbatasan demografi, tabel/fig agar tidak terpisah. Tanggal Kata Pengantar yang direncanakan 5 Desember 2026 perlu dicek saat final; jangan mengklaim tanggal telah terjadi jika belum. Tinjau spasi caption lama (`Tabel 2. 1` vs `Tabel 2.1`) dan daftar isi/daftar gambar ketika final, bukan revisi substansi BAB yang terkunci. Grafik kategorikal 16 panel untuk lampiran. PDF V2 masih memuat placeholder BAB III A/B dan caption 3.X, karena dibuat sebelum Step 3.1; gunakan DOCX terbaru, bukan V2 sebagai dasar penyuntingan.

### Step 3.1–3.4
- Gambar 3.1 telah dibuat dan pengguna mengonfirmasi dimasukkan setelah paragraf akhir BAB III A, dengan pengantar: “Berdasarkan tahapan metodologi yang telah dijelaskan, alur pelaksanaan proyek menggunakan CRISP-DM dapat disajikan secara sistematis sebagaimana ditunjukkan pada Gambar 3.1.” Caption: “Gambar 3.1 Alur Metodologi Pelaksanaan Proyek Menggunakan CRISP-DM”; sumber “Dokumen Pribadi (2026), diadaptasi dari Dwitiyanti (2026).” Aset bernama `Gambar_3.1_Alur_Metodologi_CRISP_DM.png` (di luar grafik notebook). Gambar distribusi kelas menjadi Gambar 3.2.
- T3.8 Q3 TotalCharges sebelum pengolahan: **3.838,612**, bukan 3.838,613; sudah dikonfirmasi.
- T3.10 MonthlyCharges: batas bawah **-45,8437**, batas atas **171,5062**; sudah dikonfirmasi. Tidak perlu revisi kode.
- D.3 dan keenam tabel T3.13–3.18 telah cocok dengan notebook menurut verifikasi sebelumnya. Tidak ada koreksi angka. DOCX aktual belum diperiksa. Pastikan dua rumus ditempatkan pada b.4) dan b.5) jika pengguna menyetujui. Rumus berikut dan definisi keterangannya:

`TS_i = Σ(j=1..8) I_ij` dengan TS_i jumlah layanan pelanggan i; I_ij indikator layanan j, 1 bila digunakan, 0 bila tidak. MultipleLines tidak dihitung.

`AMS_i = TC_i / t_i` jika t_i > 0; `AMS_i = 0` jika t_i = 0. TC_i adalah TotalCharges setelah pembersihan, t_i adalah tenure bulan. Nol adalah sentinel, bukan biaya historis aktual; apabila TC diimputasi maka AMS juga merupakan estimasi. Jangan membagi nol.

## 5. Pemetaan tabel/figur yang sudah dibuat

### BAB II — 28 tabel, 10 gambar utama

| Tabel | Isi | Sumber |
|---|---|---|
| 2.1 | Identitas dataset | Sumber IBM/Kaggle dan hash |
| 2.2 | Deskripsi 21 atribut | 01_daftar_atribut.csv dan sumber |
| 2.3 | Kelompok atribut | 04_pengelompokan_fitur.csv |
| 2.4 | Kandidat fitur berdasarkan jenis | 04_pengelompokan_fitur.csv |
| 2.5 | Representasi variabel target | TARGET_MAPPING |
| 2.6 | Distribusi Tipe Data Awal | 03_distribusi_tipe_data.csv |
| 2.7 | Statistik Deskriptif Fitur Numerik | 05_statistik_numerik.csv |
| 2.8 | Statistik Deskriptif Fitur Kategorikal | 06_statistik_kategorikal.csv |
| 2.9 | Distribusi Variabel Target | 08_distribusi_target.csv |
| 2.10 | Pemeriksaan nilai kosong | 09_pemeriksaan_missing_value.csv |
| 2.11 | Karakteristik missing TotalCharges | 10_detail_missing_totalcharges.csv |
| 2.12 | Duplikasi | 11_pemeriksaan_duplikasi.csv |
| 2.13 | IQR | 13_pemeriksaan_outlier_iqr.csv |
| 2.14 | Konsistensi antaratribut | 16_konsistensi_antaratribut.csv |
| 2.15 | Ringkasan kualitas | 17_ringkasan_kualitas_data.csv |
| 2.16 | Statistik numerik EDA train | 20_eda_statistik_numerik.csv |
| 2.17 | Ringkasan distribusi kategori dominan | 21_eda_distribusi_kategorikal.csv (pilihan 8 atribut) |
| 2.18 | Churn demografi | 22_eda_churn_demografi.csv |
| 2.19 | Churn layanan internet | 23_eda_churn_layanan.csv |
| 2.20 | Churn layanan tambahan | 23_eda_churn_layanan.csv |
| 2.21 | Kontrak dan pembayaran | 24_eda_churn_kontrak_pembayaran.csv |
| 2.22 | Numerik terhadap target | 25_eda_numerik_terhadap_churn.csv |
| 2.23 | Kelompok tenure | 26_eda_churn_kelompok_tenure.csv |
| 2.24 | Korelasi Pearson | 27_eda_korelasi_pearson.csv |
| 2.25 | Kombinasi kontrak dan internet | 28_eda_multivariat.csv |
| 2.26 | Karakteristik Kelompok Pelanggan dengan Tingkat Churn Relatif Tinggi | Ringkasan EDA train |
| 2.27 | Pertimbangan Strategi Retensi Berdasarkan Hasil EDA | Interpretasi EDA |
| 2.28 | Kandidat Pengembangan Fitur Berdasarkan Hasil EDA | Rancangan lima fitur |

| Gambar | File sumber dalam results/figures/ |
|---|---|
| 2.1 Distribusi target | 01_distribusi_target.png |
| 2.2 Boxplot numerik | 02_boxplot_numerik.png |
| 2.3 Distribusi fitur numerik | 04_distribusi_fitur_numerik.png |
| 2.4 Churn demografi | 06_churn_demografi.png |
| 2.5 Churn layanan | 07_churn_layanan.png |
| 2.6 Churn kontrak/pembayaran | 08_churn_kontrak_pembayaran.png |
| 2.7 Fitur numerik terhadap churn | 09_fitur_numerik_terhadap_churn.png |
| 2.8 Churn kelompok tenure | 10_churn_kelompok_tenure.png |
| 2.9 Heatmap korelasi | 11_heatmap_korelasi.png |
| 2.10 Churn kontrak/internet | 12_churn_kontrak_internet.png |
| Lampiran (nomor ditetapkan final) | 05_distribusi_fitur_kategorikal.png (16 panel) |

### BAB III — 18 tabel dan 2 gambar hingga D.3

Tabel 3.1–3.2 berasal dari A/B Step 3.1 (metodologi, lingkungan/konfigurasi); Tabel 3.3–3.5 dari C (dimensi split, distribusi kelas, overlap profil). Judul persis T3.1–3.5 harus disalin dari DOCX terbaru, bukan ditebak dari PDF V2 yang masih menggunakan placeholder. Sumber: `environment.json`, `split_metadata.json`, CSV 18–19, output Cell 25–29, rancangan Cell 40–42.

| Tabel | Judul | Sumber |
|---|---|---|
| 3.6 | Aturan Penanganan Nilai Kosong Atribut *TotalCharges* | Aturan Cell 44 |
| 3.7 | Perbandingan Kondisi Data Sebelum dan Sesudah Penanganan Nilai Kosong | 30_perbandingan_missing_value.csv |
| 3.8 | Perbandingan Statistik Deskriptif Atribut *TotalCharges* | 32_statistik_totalcharges_cleaning.csv / Cell 45 |
| 3.9 | Perbandingan Duplikasi Profil Sebelum dan Sesudah Imputasi | 33_duplikasi_setelah_imputasi.csv / Cell 48 (ID dicek terpisah) |
| 3.10 | Hasil Pemeriksaan *Outlier* Setelah Imputasi | 34_iqr_setelah_imputasi.csv / Cell 49 |
| 3.11 | Hasil Pemeriksaan Aturan Validasi Data | 36_hasil_aturan_validasi.csv (kelompok) |
| 3.12 | Hasil Pengujian Komponen Validasi Data | 38_pengujian_komponen_validasi.csv (kelompok) |
| 3.13 | Definisi Kandidat Pengembangan Fitur | 39_definisi_fitur_tambahan.csv |
| 3.14 | Distribusi dan Tingkat *Churn* Berdasarkan Fitur Tambahan | 42_analisis_churn_fitur_tambahan.csv |
| 3.15 | Statistik Deskriptif Fitur Numerik Tambahan | 41_statistik_fitur_tambahan.csv |
| 3.16 | Perbandingan *AverageMonthlySpending* Berdasarkan Kelas Target | 43_average_monthly_spending_target.csv |
| 3.17 | Pasangan Fitur Numerik dengan Korelasi Relatif Tinggi | 44_korelasi_fitur_numerik.csv / Cell 58 |
| 3.18 | Hasil Pengujian Komponen Pengembangan Fitur | 45_pengujian_feature_engineering.csv |
| 3.19 dst. | Transformasi Fitur Kategorikal dan lanjutan | Belum dibuat, dari hasil aktual Step 3.5 |

Gambar 3.1 diagram CRISP-DM, Gambar 3.2 `03_distribusi_kelas_train_test.png`. Tidak ada gambar tambahan untuk D.1–D.3. Gambar 3.3 tersedia untuk step berikutnya bila diperlukan. Tabel CSV 29–45 tidak semuanya masuk isi laporan; simpan sebagai bukti. Angka terverifikasi lihat PROGRESS.md; jangan menyalin tabel interaktif chat sebagai screenshot.

## 6. Panduan menulis D.4 berikutnya

Urutan yang diusulkan, sesuaikan dengan hasil notebook: (a) pemilihan metode transformasi kategorikal (perbandingan metode dan alasan OHE), (b) pengelompokan fitur dan konfigurasi encoder kedua skenario, (c) implementasi dan pemeriksaan hasil transformasi (kategori, contoh pemetaan, nama kolom, dimensi aktual), (d) pengujian dan pencegahan kebocoran data. Jangan mengulang uraian seluruh EDA. Jelaskan perbedaan `handle_unknown` encoder vs validator, full one-hot biner, serta kategori berurutan yang tidak dipaksa menjadi angka ordinal. Tabel pertama T3.19, judul ditetapkan setelah kode. Angka 43/51 indikator dan 46/56 total baru ekspektasi berdasarkan kategori; verifikasi sebelum naskah menyatakannya sebagai hasil. Jangan menulis “seluruh CV berhasil” bila CV belum dilakukan. Belum perlu referensi baru jika modul mencukupi; dokumentasi scikit-learn bisa ditambahkan bila memang dikutip dan sudah diperiksa.

## 7. Penyusunan hasil dan interpretasi ilmiah

BAB IV harus memisahkan baseline, eksperimen fitur, tuning, evaluasi final dan pembahasan. Laporkan mean±std CV (atau tabel per fold), selisih tuned–baseline pada kondisi yang sama, biaya komputasi, parameter terbaik aktual, confusion matrix dengan urutan label, recall/FN, precision/FP, AP dan ROC-AUC. F1 positif bukan macro/weighted. Jelaskan alasan pemilihan sebelum test; jika pemenang CV tidak tertinggi pada holdout, jangan mengganti pemenang dari holdout. Ketidakseimbangan kelas tidak otomatis berarti SMOTE diperlukan. Jika interpretasi importance digunakan, jelaskan jenis dan keterbatasan. Jangan menjadikan hubungan deskriptif fitur atau importance sebagai sebab-akibat; hindari klaim model dapat memprediksi pelanggan nyata secara prospektif. Jawab rumusan masalah satu per satu.

BAB V: screenshot yang benar-benar diambil dari aplikasi berjalan, penjelasan input/output dan contoh sintetis, validasi, versi pipeline, lokal/cloud jika benar-benar dilakukan, hasil pengujian, batas penggunaan. BAB VI: kesimpulan terukur yang sesuai dengan hasil aktual dan rekomendasi penelitian lanjut (data temporal/operasional, validasi eksternal, fairness, kalibrasi, monitoring drift, evaluasi retensi). Jangan mengarang keuntungan finansial. Hasil demo tidak sama dengan keberhasilan bisnis.

## 8. Daftar pustaka yang sudah tersedia

Enam entri berikut berasal dari daftar pustaka V2 (halaman tercetak 74), dipertahankan. Metadata publikasi belum diverifikasi ulang secara eksternal pada saat pembuatan paket; cek DOI/halaman resmi bila akan mengubah atau menambah sitasi. APA: hanging indent 1,27 cm, judul jurnal dan volume italic; judul artikel tidak italic. Jangan mengganti n.d.-a / n.d.-b tanpa menyesuaikan semua sitasi IBM.

BlastChar. (n.d.). *Telco customer churn* [Data set]. Kaggle. https://www.kaggle.com/datasets/blastchar/telco-customer-churn

Chang, V., Hall, K., Xu, Q. A., Amao, F. O., Ganatra, M. A., & Benson, V. (2024). Prediction of customer churn behavior in the telecommunication industry using machine learning models. *Algorithms, 17*(6), 231. https://doi.org/10.3390/a17060231

Dwitiyanti, N. (2026). *Modul machine learning*. Unindra Press.

Edwine, N., Wang, W., Song, W., & Ssebuggwawo, D. (2022). Detecting the risk of customer churn in telecom sector: A comparative study. *Mathematical Problems in Engineering, 2022*, Article 8534739. https://doi.org/10.1155/2022/8534739

IBM. (n.d.-a). *Data analysis, model building and deploying with WML on IBM Cloud Pak for Data* [Source code and sample data]. GitHub. https://github.com/IBM/telco-customer-churn-on-icp4d

IBM. (n.d.-b). *Telco customer churn*. IBM Documentation. https://www.ibm.com/docs/en/cognos-analytics/12.1.x?topic=samples-telco-customer-churn

Modul Pertemuan 15 digunakan sebagai materi pedoman kuliah; jangan mengarang nama penulis/tahun terpisah apabila belum ada pada slide. Gunakan Dwitiyanti (2026) untuk modul utama dan tambahkan entri slide hanya jika identitas bibliografis tersedia dan dikutip. Cek semua sitasi in-text mempunyai entri, dan sebaliknya. Hindari sitasi web yang tidak pernah dibaca.

## 9. Finalisasi presentasi (Fase 7)

Durasi 10–15 menit sesuai Bab 14.7/14.16 dan slide 25. Usulan urutan: judul dan masalah bisnis; tujuan/RM; dataset dan distribusi kelas; temuan EDA utama; CRISP-DM; pipeline dan dua skenario; baseline dan tuning; hasil komparasi dan error analysis; model pilihan; demo Streamlit; kesimpulan dan keterbatasan. Sesuaikan jumlah slide, fokus teknis dan manfaat bisnis, gunakan grafik yang terbaca, jangan menjejalkan seluruh tabel laporan. Semua hasil berasal dari notebook final, bukan contoh modul. Siapkan catatan pembicara, alur demo offline jika hosting tidak tersedia, serta kemungkinan pertanyaan dosen (leakage, imbalance, mengapa F1, mengapa model tertentu, perbedaan CV/test, mengapa FE atau tidak). Verifikasi PPTX dapat dibuka dan render, durasi masuk akal. Jangan publikasikan slide dengan identitas pribadi tanpa persetujuan.

## 10. Checklist QA laporan

Cocokkan judul dan 5 RM; pertahankan BAB I/II; verifikasi revisi; cek Tabel 3.1–3.18 dan Gambar 3.1–3.2 pada Word aktual; angka baru bersumber output; istilah Inggris italic; nama/urutan fitur tepat; metodologi konsisten; tidak ada placeholder 3.X/XXXXX, teks draf, klaim tidak didukung; referensi dan caption benar; seluruh TOC/daftar terbarui; render halaman dan periksa; simpan versi kerja dan final secara terpisah. Laporkan secara spesifik bagian yang belum dapat diperiksa. Jangan mengunci D.3 atas nama pengguna sebelum persetujuan administratif atau prompt lanjutan yang menyatakannya.
