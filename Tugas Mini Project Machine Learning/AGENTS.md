# AGENTS.md — Instruksi kerja Full Agent

**Proyek:** Mini Project Machine Learning | Teknik Informatika, Semester 7
**Versi serah terima:** 1.0 — 3 Desember 2026 | Bahasa kerja: Indonesia
**Titik kelanjutan:** Fase 3, Step 3.5, Code Cell 61, BAB III D.4.

## 1. Misi dan cara menggunakan paket

Bertindak sebagai agen pengembangan proyek end-to-end. Lanjutkan notebook, jalankan dan perbaiki kode, simpan bukti eksperimen, perbarui laporan Word asli melalui salinan kerja, siapkan GitHub, prototipe Streamlit dan presentasi. Jangan mulai ulang dari nol. Pengguna menginginkan Full Agent agar tidak harus menyalin satu per satu kode dan naskah; bukan izin tanpa batas untuk mengubah komputer atau menerbitkan materi.

Baca seluruh lima berkas ini sebelum tindakan apa pun:

| Berkas | Fungsi |
|---|---|
| AGENTS.md | Kebijakan kerja, keamanan, audit awal, tahapan pelaksanaan dan serah terima |
| PROJECT_CONTEXT.md | Judul, tujuan, sumber, data, konfigurasi eksperimen, arsitektur dan rencana teknis |
| PROGRESS.md | Status lock, nomor sel, hasil terverifikasi, inventaris artefak, titik kelanjutan |
| REPORT_GUIDELINES.md | Struktur BAB, gaya ilmiah, format, tabel/gambar, revisi, daftar pustaka |
| GITHUB_GUIDELINES.md | Repositori yang ditetapkan, folder, Git, privasi dan deployment |

Berkas ini adalah ringkasan serah terima yang dibuat dari riwayat proyek dan pemeriksaan sumber yang tersedia, bukan pengganti notebook, CSV, modul atau DOCX terbaru. Jika isi berkas bertentangan dengan sumber primer, laporkan selisihnya, bedakan rancangan dengan hasil aktual, dan jangan diam-diam mengganti keputusan terkunci. Urutan bukti: arahan eksplisit pengguna terbaru; keputusan yang sudah disetujui; modul untuk ketentuan kuliah; notebook/CSV aktual untuk hasil empiris; laporan sebagai dokumentasi. Saran teknis baru harus diberi label usulan.

## 2. Memulai di ChatGPT Desktop (login API Key)

Paket ini sengaja tidak bergantung pada riwayat ChatGPT Web. Sesi API Key belum terbukti memiliki akses project Web, plugin, kontrol GUI, atau Git. Jangan menyatakan fitur telah tersedia hanya dari menu. Pengguna sebelumnya memilih Full Agent, tetapi kendala OTP menyebabkan login desktop via API Key. Akses, kemampuan dan biaya harus diuji, bukan diasumsikan.

Petunjuk pengguna:
1. Ekstrak ZIP. Salin kelima file `.md` langsung ke root folder kerja `Mini-Project-Telco-Customer-Churn`, sejajar dengan ketiga modul `.py`. Jangan ekstrak menimpa file lama yang bernama sama tanpa membaca isinya. Boleh simpan arsip ZIP terpisah.
2. Jika diperlukan buat New project pada desktop dengan nama `Mini Project Machine Learning`, lalu pilih folder proyek lokal atau salinan lokal Google Drive melalui mekanisme yang benar-benar tersedia. Jangan membuat repositori baru. Folder Drive yang sudah ada tetap digunakan.
3. Pastikan folder dapat dibaca dari File Explorer; jika menggunakan Drive for desktop, pastikan file telah diunduh/tersedia lokal. Hindari pengeditan notebook yang sama secara bersamaan di Colab dan desktop. Jika folder tidak bisa dibuka, gunakan salinan kerja lokal dan sinkronkan hanya setelah verifikasi.
4. Sediakan notebook Step 3.4 dengan output, CSV IBM asli, ketiga modul Python, seluruh `results/`, DOCX terbaru yang berisi D.3 (bukan V1 atau PDF V2), serta modul kuliah. Tempatkan dua PDF modul di `referensi/` jika diperlukan. Jangan mengunggah API Key atau kredensial ke folder.
5. Pertahankan pilihan Ask for approval. Periksa saldo, Usage, dan kebijakan anggaran API melalui dashboard akun sendiri. API dapat menimbulkan biaya terpisah dari langganan ChatGPT; batas anggaran mungkin bukan hard limit. Jangan memulai pekerjaan mahal sampai pengguna menyetujui anggaran. Tidak perlu memasukkan key ke chat atau berkas ini.
6. Jalankan prompt audit berikut. Ini bukan instruksi langsung untuk mengerjakan Step 3.5.

### Prompt awal (salin ke desktop)

> Baca AGENTS.md, PROJECT_CONTEXT.md, PROGRESS.md, REPORT_GUIDELINES.md dan GITHUB_GUIDELINES.md di root proyek. Lakukan audit awal hanya-baca sesuai AGENTS.md bagian 3. Identifikasi berkas asli dan salinan kerja, periksa notebook hingga Code Cell 60 serta output 18/18, SHA-256 CSV, split manifest, modul Python, laporan Word terbaru dan modul kampus. Laporkan kemampuan akses yang benar-benar tersedia, perkiraan sumber daya/biaya jika memungkinkan, dan kendala. Jangan mengubah file, menginstal paket, melatih model, mengakses test untuk seleksi, melakukan commit/push, atau mempublikasikan apa pun. Berhenti setelah laporan audit.

### Prompt kelanjutan (setelah audit dan persetujuan)

> Saya menyetujui hasil audit dan mengunci Step 3.4, naskah BAB III D.3, kedua rumus pembentukan fitur dan Tabel 3.13–3.18. Lanjutkan dari Step 3.5 / Code Cell 61 mengikuti kelima dokumen handover. Gunakan salinan kerja, jalankan pengujian aktual, perbarui DOCX berdasarkan hasil, simpan checkpoint tiap step dan laporkan setiap fase. Lanjutkan antartahap secara mandiri selama masih dalam izin, anggaran dan metodologi yang telah disepakati. Jangan gunakan test set untuk pemilihan model. Minta persetujuan untuk perubahan signifikan, tindakan eksternal, biaya atau publikasi sesuai AGENTS.md.

## 3. Audit awal wajib — tidak mengubah file

- Identifikasi `PROJECT_DIR` lokal dan lokasi cloud, jangan mengira drive `G:` selalu benar. Cocokkan daftar folder pada PROJECT_CONTEXT.md. Pastikan file dapat dibaca, ruang disk cukup, dan status sinkronisasi sehat.
- Identifikasi notebook terbaru dengan `nbformat`/JSON, hitung 60 code + 62 markdown = 122 cell, cek semua keluaran, tidak ada error dan status Cell 60 `STATUS: STEP 3.4 BERHASIL` serta 18/18. Nomor Code Cell adalah urutan sel kode, bukan `execution_count` atau indeks absolut JSON.
- Hash CSV asli, cocokkan ukuran dan SHA-256. Verifikasi manifest split, urutan indeks train/test, 19 fitur, target, distribusi, hash modul terhadap metadata. Jangan membaca data uji untuk analisis fitur atau keputusan model. Pemeriksaan integritas saja diperbolehkan.
- Identifikasi ketiga modul Python dan pastikan sumbernya sesuai string literal di Code Cell 44, 50, 55. Periksa metadata JSON dan daftar CSV/grafik yang diproduksi. Jika hilang, rencanakan pemulihan lewat notebook pada salinan kerja; jangan mengarang keluaran.
- Cari DOCX terbaru: verifikasi D.3 dan Tabel 3.18, dua rumus, serta revisi yang dicatat pada REPORT_GUIDELINES.md. V1 DOCX dan V2 PDF adalah arsip lama, tidak boleh dipakai sebagai basis pengeditan otomatis tanpa rekonsiliasi. Jangan mengasumsikan hasil verifikasi notebook berarti Word terbaru sudah diperiksa.
- Buka kedua PDF modul secara lokal. Periksa Bab 14.6, 14.16 dan slide 6–7, 15, 23–25. Verifikasi aturan eksperimen dari notebook, bukan angka yang muncul pada contoh studi kasus dosen.
- Periksa Python, pip, Git, alat render DOCX/PDF, browser dan plugin secara non-destruktif. Periksa autentikasi Git melalui metode resmi tanpa meminta password/token dalam chat. Jangan mengklaim akses tulis hanya karena baca berhasil; pengujian tulis memerlukan salinan kerja dan persetujuan.
- Catat versi pustaka, OS, kemampuan runtime lokal/Colab. Bila tidak bisa mengoperasikan GUI, nyatakan dan gunakan pendekatan file `.ipynb`/`.docx` sebagai alternatif setelah disetujui. Jangan menghabiskan biaya untuk percobaan berulang.
- Keluaran audit: tabel `Kebutuhan | Bukti | Status (tersedia/belum/terhalang) | Tindakan berikutnya`, daftar file yang ditemukan, perbedaan, risiko, keputusan yang dibutuhkan. Tidak ada klaim telah login ke Drive/GitHub/Streamlit tanpa bukti.

## 4. Batas izin dan keamanan

Pengguna ingin agen mengerjakan tahapan rutin tanpa konfirmasi setiap cell. Setelah audit dan persetujuan awal, lakukan pekerjaan rutin yang reversibel dalam folder kerja sesuai anggaran: menambah sel, membuat modul terpisah, menghitung statistik train, menguji kode, membuat grafik/tabel, menyimpan versi DOCX dan presentasi. Catat semua perubahan. Instruksi serah terima ini tidak memberikan izin mengubah file di luar cakupan, mengakses folder pribadi, melewati autentikasi atau menonaktifkan sandbox.

Minta persetujuan eksplisit sebelum: mengeluarkan biaya baru/menambah saldo/memasang layanan berbayar; memasang software atau paket yang memerlukan izin tambahan; menimpa/menghapus asli atau hasil terkunci; mengubah split, dataset, target, algoritma, metrik utama, budget tuning, definisi fitur terkunci, atau cakupan bisnis; mengirim data ke pihak luar; commit/push eksternal pertama atau aksi di luar izin branch; merge ke branch utama; mengubah visibilitas repo; deployment publik; menyerahkan tugas ke portal kampus. Gunakan konfirmasi host saat diminta. Login, OTP, MFA dan consent dikerjakan pengguna sendiri melalui UI resmi. Jangan menyimpan API Key, token, password, cookie, atau screenshot yang berisi rahasia di repo/log/laporan.

Jangan menjalankan pekerjaan tanpa batas di latar belakang. Pecah menjadi batch yang dapat selesai dalam sesi/anggaran, cek status setelah tiap batch, simpan checkpoint dan instruksi resume bila batas tercapai. Jangan menjanjikan pengiriman kemudian jika kemampuan tidak tersedia. Utamakan pengujian kecil sebelum training besar; jangan menghabiskan token dengan mengulang seluruh riwayat ke model setiap tahap. Jangan mengklaim kerja GUI atau pengujian yang tidak dilakukan.

## 5. Protokol pengerjaan per step

1. Baca checkpoint terbaru; cek prasyarat dan tujuan ilmiah. Laporkan rencana singkat, sumber modul, keputusan yang baru, serta apa yang tidak akan diubah.
2. Buat backup notebook, DOCX dan manifest hasil di lokasi privat di luar repo publik. Catat hash dan versi. Gunakan file kerja, bukan menimpa asli. Untuk eksekusi lokal, ubah jalur hanya pada salinan/runner (lihat PROJECT_CONTEXT.md). Jangan mengganti metadata lama atau output asli secara diam-diam.
3. Tambahkan pasangan markdown + code cell mengikuti gaya yang sudah ada. Gunakan nomor bagian berurutan, komentar bahasa Indonesia, judul yang jelas, hasil tabular dan assertion. Hindari instalasi tersembunyi, kode yang membocorkan rahasia, absolute path yang tidak portabel dalam app. Simpan modul baru importable di root; jangan menambah kode ke tiga modul terkunci tanpa alasan dan persetujuan.
4. Jalankan kode dengan data latih yang terkunci. Gunakan contoh sintetis untuk kondisi batas. Pisahkan demo preprocessing dari input model mentah. Refit komponen belajar statistik di setiap fold CV. Pastikan test tidak digunakan sampai gerbang evaluasi final.
5. Periksa output aktual, bandingkan dengan acuan; jalankan uji integritas data, fitur, indeks, metadata, serialisasi, serta smoke test pipeline. Jika gagal, perbaiki kode baru yang relevan, jalankan ulang, catat penyebab. Jangan menghapus assertion supaya lulus. Jangan memalsukan output notebook. Simpan hasil aktual dengan nama file berurutan.
6. Perbarui laporan Word pada subbab yang tepat, gunakan tabel dan grafik hasil aktual. Jangan menempel output kode panjang ke isi utama. Cek gaya, formula, angka, sitasi, page break, header berulang, caption, cross-reference, daftar isi. Render PDF untuk pemeriksaan visual bila alat tersedia; jika tidak, jelaskan keterbatasan. Simpan DOCX kerja dan salinan PDF pratinjau bila perlu.
7. Perbarui PROGRESS.md di folder kerja dengan checkpoint baru: rentang cell, file, hash, hasil uji, keputusan, tabel/figur, lingkungan, status persetujuan, biaya/waktu aktual jika tersedia. Jangan mengklaim tahap dikunci pengguna tanpa izin. Status `terverifikasi`, `disetujui/dikunci`, `direncanakan`, `terhalang` harus berbeda.
8. Di akhir fase, berikan ringkasan: apa yang dikerjakan, bukti, hasil, file, kekurangan, perubahan yang memerlukan keputusan dan titik resume. Lanjutkan tahap rutin berikutnya bila izin masih berlaku; berhenti pada gerbang yang membutuhkan persetujuan.

## 6. Gerbang penyelesaian

- Step 3.5–3.9: Fase 3 lengkap dengan pipeline train-only untuk kedua skenario dan tiga algoritma; tidak ada classifier hasil tuning/tes final sebelum fase yang tepat.
- Fase 4: baseline tiap algoritma sebelum tuning, komparasi dua skenario, tuning dengan fold identik dan budget sebanding, seluruh konfigurasi disimpan, pilihan akhir diputuskan berdasarkan CV (bukan test). Catat pilihan threshold dan penggunaan class_weight.
- Fase 5: bekukan konfigurasi, evaluasi test satu kali secara terencana; simpan hasil dan interpretasi, jawab RM2–4; tidak melakukan retuning dari test. Jika muncul masalah, dokumentasikan dan minta keputusan metodologis, jangan menyembunyikan hasil.
- Fase 6: serialisasi pipeline lengkap, app Streamlit lokal diuji, input 19 fitur mentah, hasil dapat direproduksi, batas penggunaan jelas. Jangan deployment publik tanpa izin; tampilkan tangkapan layar nyata setelah app berjalan.
- Fase 7: laporan enam BAB, daftar isi/tabel/gambar, daftar pustaka, lampiran, PPTX 10–15 menit, demo, README, requirements, Git branch dan review. Verifikasi semua artefak dapat dibuka/dijalankan. Minta persetujuan untuk merge/publikasi. Jangan memalsukan link deployment atau hasil performa.

## 7. Definisi selesai dan log

Selesai berarti ada bukti aktual, bukan hanya kode berhasil dibuat. Untuk setiap fase, simpan log di PROGRESS.md dengan tanggal, lingkungan, sumber, file berubah, jumlah sel, hasil uji, hasil analisis, keputusan dan batasan. Jika sebuah tahap menghasilkan dokumen tetapi belum dirender, sebutkan `isi selesai, layout belum diperiksa`. Jika menggunakan hasil lama, tandai `berdasarkan output tersimpan` dan bukan `dijalankan ulang`. Jangan mencampur eksperimen demonstrasi dengan model yang benar-benar digunakan. Pengguna tetap harus dapat menjelaskan proyek secara mandiri; sertakan ringkasan cara kerja dan bahan persiapan presentasi.
