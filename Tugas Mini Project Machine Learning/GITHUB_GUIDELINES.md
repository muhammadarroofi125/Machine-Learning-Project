# GITHUB_GUIDELINES.md — GitHub, publikasi dan deployment

**Versi:** 3 Desember 2026. Baca AGENTS.md dan PROJECT_CONTEXT.md. Belum ada tindakan GitHub yang dilakukan atau izin akses tulis yang diverifikasi pada saat handover.

## 1. Tujuan yang telah ditetapkan pengguna

Gunakan repositori yang sudah ada, bukan membuat repositori baru:

- URL: https://github.com/muhammadarroofi125/Machine-Learning-Project
- Pemilik/repo: `muhammadarroofi125/Machine-Learning-Project`
- Nama folder baru persis: **`Tugas Mini Project Machine Learning`** (spasi dan kapitalisasi dipertahankan).
- Seluruh tugas sebelumnya dan file di luar folder tujuan tidak boleh dihapus, diganti nama, diubah atau dipindahkan.
- Branch kerja yang diusulkan: `mini-project-machine-learning`. Cek branch yang telah ada dan default branch nyata; jangan mengasumsikan `main` atau `master`. Minta persetujuan sebelum aksi remote pertama. Jangan mengubah visibilitas repo yang sudah ada.

Nama folder GitHub berbeda dari nama folder lokal/Drive `Mini-Project-Telco-Customer-Churn`. Jangan mengubah jalur notebook lama secara sembarang. Gunakan clone repo sebagai area staging dan salin hanya artefak yang diizinkan dari folder kerja. Jangan menjadikan seluruh Google Drive sebagai Git repository.

## 2. Struktur target (rancangan, bukan hasil upload)

```text
Machine-Learning-Project/
├── ... tugas lama (tetap utuh)
└── Tugas Mini Project Machine Learning/
    ├── dataset/
    │   └── README.md
    ├── notebooks/
    │   └── Telco_Customer_Churn_Prediction.ipynb
    ├── model/
    │   └── best_model.joblib          # jika ukuran/izin mendukung
    ├── results/
    │   ├── figures/
    │   ├── tables/
    │   └── metrics/
    ├── deployment/
    │   └── app.py
    ├── laporan/                       # hanya salinan yang diizinkan
    ├── presentasi/                    # hanya salinan yang diizinkan
    ├── telco_preprocessing.py
    ├── telco_validation.py
    ├── telco_features.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md
```

Modul baru untuk pipeline dapat ditambahkan bila dibuat pada tahap berikutnya. Folder kosong tidak dilacak Git; jangan memalsukan model/file hasil yang belum ada. Jika perlu, README menjelaskan bahwa direktori dibuat saat notebook dijalankan. Jangan publikasi `referensi/` berisi modul kampus, backup, handover internal, laporan/presentasi asli berisi NPM/identitas atau CSV mentah tanpa izin. Nama file model dan lokasi dependencies disesuaikan hasil akhir. Jika aplikasi diletakkan pada deployment/, tes penemuan requirements dan jalur import pada host aktual; jangan mengubah root repo yang berisi proyek lain tanpa izin.

## 3. Audit akses Git — lakukan dulu, hanya baca

Periksa ketersediaan `git --version`, akses direktori clone lokal, `git status`, `git remote -v`, `git branch -a`, default branch via `git remote show origin` atau mekanisme resmi lain. Jangan mengeluarkan nilai credential ke chat/log. Repo belum tentu dapat diakses hanya karena URL ada. Plugin GitHub baca tidak membuktikan izin tulis. Jika perlu autentikasi melalui Git Credential Manager, GitHub CLI/SSO atau UI resmi, pengguna login sendiri; jangan meminta PAT atau password di chat. Jika akses hanya baca, buat paket/patch yang siap ditinjau atau folder staging privat; jangan mengklaim push.

Jika clone belum ada, setelah pengguna memberi izin akses jaringan/lokasi, gunakan folder clone terpisah di lokal (contoh perintah PowerShell; path harus disesuaikan). Jangan clone ke root Drive proyek yang sudah penuh.

```powershell
# Contoh, bukan perintah yang sudah dijalankan
Set-Location 'C:\path\ke\workspace'
git clone https://github.com/muhammadarroofi125/Machine-Learning-Project.git
Set-Location 'Machine-Learning-Project'
git status --short
git remote -v
git branch -a
```

Jika clone ada, jangan reset/pull paksa saat ada perubahan lokal. Cek status dan backup perubahan pengguna. Untuk branch kerja, cek branch lokal/remote dan default branch, lalu buat branch dari default branch aktual yang terbaru jika aman. `git switch -c mini-project-machine-learning` hanya jika branch belum ada dan current base benar. Jika branch ada, gunakan branch yang sama secara aman, jangan membuat branch duplikat. Jangan force checkout/rebase/reset yang membuang pekerjaan pengguna.

## 4. Alur kerja Git dan checkpoint

Setelah audit, persetujuan dan pemeriksaan privasi, gunakan branch kerja. Salin hasil yang telah diverifikasi ke folder tujuan sesuai allowlist. Cek diff untuk memastikan tidak ada perubahan di luar folder. Commit lokal dapat dilakukan setelah persetujuan; push ke remote hanya jika diizinkan. Jika pengguna memberikan izin eksplisit untuk push rutin pada branch kerja, tidak perlu meminta izin tiap commit dalam cakupan itu; merge dan perubahan visibilitas tetap memerlukan izin khusus.

Contoh perintah setelah file di-stage dengan allowlist dan persetujuan:

```powershell
# Jalankan di root clone, bukan root Drive proyek
$target = 'Tugas Mini Project Machine Learning'
git status --short
git diff --stat
# Tambahkan path terpilih, jangan git add . seluruh repo
git add -- "$target/README.md" "$target/dataset/README.md"
# Tambah file lain satu per satu setelah pemeriksaan
git diff --cached --stat
git diff --cached --name-only
git diff --cached --check
# Hanya setelah yakin diff berisi file yang diizinkan
git commit -m "docs: initialize mini project documentation"
# Setelah izin push remote
git push -u origin mini-project-machine-learning
```

Pastikan output `git diff --cached --name-only` hanya berisi folder target; jika ada file lain, hentikan sebelum commit, jangan membuang perubahan orang lain. Jangan gunakan `git add .`, `git push --force`, `git reset --hard`, `git clean -fd`, penghapusan branch atau repositori. Jangan merge otomatis ke default branch. Jika push gagal, laporkan error tanpa meminta kredensial rahasia. Jika konflik, jangan menimpa tugas lama; selesaikan dengan review.

Usulan commit berdasarkan fase (bukan riwayat aktual, karena proyek sudah berjalan sebelum GitHub):

| Commit/checkpoint | Isi |
|---|---|
| `docs: initialize mini project folder` | README dan struktur, sumber data |
| `feat: import verified notebook through data understanding` | Snapshot nyata bila memang tersedia, bukan memalsukan commit lama |
| `feat: complete data preparation pipeline` | Notebook dan modul sampai Step 3.9, hasil terpilih |
| `feat: add baseline and hyperparameter search` | Modeling Fase 4, bukti CV |
| `feat: finalize model evaluation` | Metrik dan artefak final yang aman |
| `feat: build Streamlit churn prediction app` | App + model/dependencies yang diizinkan |
| `docs: finalize project documentation` | README, laporan/presentasi yang telah diizinkan |

Karena Step 3.4 telah selesai, commit awal boleh berupa snapshot hingga Step 3.4/3.9 yang benar-benar ada. Jangan membuat commit bertanggal lampau atau mengklaim setiap fase telah dipush bila belum. Catat SHA commit, branch, file dan hasil CI/smoke test jika ada. Tampilkan PR/diff untuk pengguna sebelum merge. Dosen harus dapat membuka folder tujuan pada branch/default yang akhirnya disetujui.

## 5. Kebijakan data, privasi dan lisensi

Sebelum commit/push apa pun, periksa isi setiap file, bukan hanya ekstensi. Repositori mungkin publik; branch tidak menyembunyikan data dari publik. Jangan mengandalkan `.gitignore` untuk menghapus file yang sudah terlanjur dilacak. Jangan mengunggah informasi sensitif lalu berencana menghapusnya dari commit berikutnya.

| Artefak | Kebijakan |
|---|---|
| CSV mentah IBM | Default tidak dipublikasikan sampai izin redistribusi jelas; gunakan README sumber, URL, ukuran, SHA-256 dan instruksi pengunduhan |
| `split_indices.csv` | Memuat customerID; simpan privat, jangan publikasikan tanpa izin/data review |
| Hasil prediksi per pelanggan, detail missing/duplikasi | Periksa ID, baris mentah, profil yang dapat direkonstruksi; publish agregat yang aman |
| Notebook dengan output | Audit output, metadata, path pribadi, ID, API Key, token, email, NPM, raw data. Gunakan salinan publik tersanitasi; pertahankan notebook asli lengkap secara privat. Jangan menghapus bukti eksekusi asli |
| Modul Python dan app | Boleh setelah review rahasia dan izin publikasi; tidak memuat secret atau data mentah |
| Model joblib | Cek izin, ukuran, kompatibilitas dan potensi data privat. Hanya model terpercaya; dokumentasikan hash. Jangan memuat file dari pihak tak dikenal |
| Laporan, presentasi | Salinan yang telah disetujui pengguna dan disanitasi, termasuk metadata DOCX/PDF/PPTX, sampul, komentar, revisi dan screenshot |
| Modul kuliah PDF, dokumen handover | Privat secara default; tidak perlu dipublikasikan; hak cipta modul kampus tidak otomatis mengizinkan upload |
| Token, password, cookies, API Key, kredensial cloud, `.env`, `.streamlit/secrets.toml` | Dilarang masuk repo, screenshot atau log |

Sumber dataset: IBM repo dan raw URL di PROJECT_CONTEXT.md. Hash harus cocok dengan `16320c9c1ec72448db59aa0a26a0b95401046bef5d02fd3aeb906448e3055e91`. Jangan pakai file `Customer Churn.csv` yang berbeda. Jangan mengklaim lisensi Apache pada kode IBM otomatis mencakup data. Gunakan kutipan dan sumber, cek ketentuan redistribusi sebelum upload. Tidak perlu mengunduh ulang bila file asli tersedia.

Usulan `.gitignore` **dalam folder mini project**, bukan root repo (verifikasi sesuai allowlist; tidak menjamin seluruh data sensitif aman):

```gitignore
# Rahasia dan lingkungan
.env
.env.*
!.env.example
.streamlit/secrets.toml
*.pem
*.key
.venv/
venv/
__pycache__/
*.py[cod]
.ipynb_checkpoints/
.pytest_cache/
# Data dan output privat
/dataset/*.csv
/results/split_indices.csv
/results/tables/10_detail_missing_totalcharges.csv
/results/tables/12_kelompok_profil_berulang.csv
/results/tables/31_detail_imputasi_totalcharges.csv
/referensi/
/backups/
/private/
# Handover internal
/AGENTS.md
/PROJECT_CONTEXT.md
/PROGRESS.md
/REPORT_GUIDELINES.md
/GITHUB_GUIDELINES.md
# Jangan masukkan dokumen akademik asli tanpa review
/laporan/*
!/laporan/README.md
/presentasi/*
!/presentasi/README.md
# OS / editor
Thumbs.db
.DS_Store
~$*.docx
~$*.pptx
```

Jika salinan laporan/presentasi yang sudah disetujui akan dimasukkan, sesuaikan whitelist eksplisit (jangan `git add -f` membabi buta). Pemeriksaan secret/privasi juga mencakup file lain yang tidak diabaikan, termasuk split_metadata dan output notebook. Jangan menghapus file publik lama pengguna. Jika secret terlanjur terpapar, sarankan revoke/rotate dan koordinasikan pembersihan riwayat dengan pengguna; jangan rewrite history sepihak.

## 6. README.md dan reproducibility

README khusus dalam `Tugas Mini Project Machine Learning` (bukan mengganti README root):

- Judul, tujuan bisnis, dataset fiktif dan sumber, struktur folder, metodologi CRISP-DM.
- Cara menyiapkan dataset: unduh dari sumber resmi, simpan `dataset/Telco-Customer-Churn.csv`, cek SHA-256, jangan redistribusi tanpa izin. Jelaskan Colab `PROJECT_DIR` dan alternatif lokal yang benar-benar diuji. Catatan runtime dan dependency.
- Cara menjalankan notebook secara berurutan, tiga modul Python dan pipeline. Ringkasan preprocessing/fit di CV, dua skenario, split dan metrik. Jangan memasukkan target ke app.
- Hasil eksperimen aktual (setelah Fase 4/5), tabel baseline dan tuned, model pilihan, alasan dan batasan. Tidak ada nilai placeholder yang terlihat sebagai hasil final.
- Cara menjalankan Streamlit lokal dengan model tersimpan, demo/URL publik hanya jika benar-benar dideploy dan disetujui. Informasi cara memperoleh model bila tidak disertakan.
- Keterbatasan, sumber, referensi modul tanpa mengunggah modul, petunjuk reproduksi, lisensi hanya jika hak telah ditentukan.

`requirements.txt` dibuat dari environment yang benar-benar diuji untuk training/deployment, terutama kompatibilitas Python, numpy, pandas, scikit-learn, joblib, Streamlit. Pisahkan dependensi notebook (matplotlib, seaborn, nbformat/nbclient bila perlu) dari runtime minimal aplikasi jika bermanfaat. Jangan pin versi hipotetis atau otomatis meng-upgrade versi serialization. Cek model file dan dependency dari checkout bersih atau direktori uji terpisah. Jika file besar melewati batas Git/hosting, dokumentasikan alternatif (rilis/artifact hosting/LFS bila memang disetujui dan tersedia), jangan mengunggah melalui cara tak resmi atau menimbulkan biaya tanpa izin.

## 7. Streamlit deployment (Fase 6)

Belum ada model atau app final. Setelah Fase 5, buat dan uji `deployment/app.py`. Jalankan dari direktori mini project lokal:

```powershell
# Di root Tugas Mini Project Machine Learning, dalam environment yang sesuai
python -m streamlit run deployment/app.py
```

Aplikasi memuat pipeline final Joblib lengkap, bukan classifier saja. Karena app berada di subfolder, resolusi path harus relatif terhadap file, misalnya `Path(__file__).resolve().parents[1]` untuk root mini project. Pastikan ketiga modul Python dan modul tambahan dapat diimpor sebelum joblib.load (mis. paket atau path import yang terdokumentasi, diuji pada checkout bersih). Jangan hardcode path Drive di app. Gunakan path model relatif, metadata versi/hash, `st.cache_resource` untuk model jika sesuai, dan tangani file tidak ditemukan dengan pesan jelas. Jangan menyimpan input sensitif. Tes 19 fitur raw, kategori/konsistensi, biaya dan tenure, sentinel, prediksi/score dan interpretasi. Tampilkan disclaimer prototipe edukatif; jangan menyamakan skor dengan probabilitas terkalibrasi. Gunakan contoh sintetis untuk demo.

Hosting Community Cloud opsional menurut modul. Jangan deploy sebelum uji lokal dan izin publikasi. Jika pengguna menyetujui deployment, konfigurasi yang direncanakan:
- Repository: `muhammadarroofi125/Machine-Learning-Project`
- Branch: branch yang sudah ditinjau dan disetujui pengguna (bukan otomatis main)
- Main file path: `Tugas Mini Project Machine Learning/deployment/app.py`
- Dependencies: lokasi yang benar-benar didukung host. Karena repo memiliki banyak tugas, periksa aturan penemuan dependency berdasarkan direktori app dan root repo sebelum deployment; bila perlu tempatkan requirements di `deployment/` tanpa mengubah tugas lama.
- Python: versi kompatibel dengan environment model yang benar-benar diuji, bukan angka yang ditebak.
- Model path: pipeline yang tersedia di repo/artefak yang disetujui, dengan hash dan prosedur load jelas.

User login Streamlit dan menghubungkan GitHub secara resmi, izin minimal repo tujuan. Jangan menyalin secret ke source; bila secrets diperlukan, pengguna mengatur di dashboard resmi. Jika kemampuan browser/API Key tidak mendukung deployment, siapkan instruksi manual singkat, jangan mengklaim app sudah live. Catat URL aktual hanya jika benar-benar tersedia; screenshot UI dan status deployment nyata untuk BAB V. Jika host menolak Python/dependency atau model file, dokumentasikan kendala dan uji alternatif yang disetujui; jangan mengganti model/threshold berdasarkan kendala hosting tanpa pencatatan.

## 8. Final review dan serah terima

Sebelum meminta merge/publikasi: pastikan diff hanya pada folder tujuan, seluruh tugas lama masih ada, tidak ada data/kredensial/dokumen privat, README akurat, file notebook tidak memiliki error, model/app dapat dimuat, versi dependency sesuai, laporan/PPTX yang diizinkan dapat dibuka. Cek tautan sumber dan tautan demo. Laporkan branch, commit SHA, file yang dipublikasikan, file yang sengaja ditahan, status app dan tindakan manual tersisa. Minta persetujuan untuk merge final; setelah berhasil, verifikasi folder pada branch yang dituju. Jangan mengklaim repo telah diubah atau deployment selesai jika hanya membuat rencana.
