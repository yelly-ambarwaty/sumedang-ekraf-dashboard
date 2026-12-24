# Dashboard Ekonomi Kreatif Kabupaten Sumedang

Proyek Ujian Akhir Semester (UAS) mata kuliah **Analitik dan Visualisasi Data** (USA-PP2360207), Program Studi Sistem Informasi (S1), Fakultas Teknologi Informasi, Universitas Sebelas April (UNSAP).

## Anggota Kelompok 5
- **Yelly Ambarwaty** (230660221033)
- **Amelia Oktaviani** (230660221127)
- **Astia Sundari Putri** (230660221020)
- **Nazwa Umaira Nanindia Ramdhani** (230660221008)
- **Aqsal Susandi Putra** (230660221107)

## Ringkasan Fitur & Kepatuhan Teknis (Soal 2 UAS)
- **Data Anonim (Bebas PII):** Menggunakan kubus agregat 4-dimensi yang setara matematis dengan **945 baris** data pelaku ekonomi kreatif Kabupaten Sumedang tanpa mengekspos identitas pribadi.
- **3 Halaman Terhubung:**
  1. `01 · Executive Overview`: KPI utama, 4 visual dengan palet warna konsisten per dimensi, kamus metrik, dan audit konsistensi angka lintas visual.
  2. `02 · Drill-Down & Matrix`: *Heatmap* matriks silang Pendapatan × Lingkup Pemasaran dengan tombol **Drill-Through ke Tabel**.
  3. `03 · Data Audit & UAS Check`: Tabel agregat interaktif, ekspor CSV terfilter, catatan kualitas data, dan ringkasan audit UAS.
- **Filter & Interaktivitas:** 3 filter utama (*Status Badan Usaha*, *Kepemilikan HKI*, *Lingkup Pemasaran*), preset *Prioritas HKI Luar Kabupaten*, dan *tooltip* interaktif berbasis Plotly.
- **Uji Skenario Edge Case:** Dilengkapi simulasi data kosong (0 baris), nol semua, nilai ekstrem (*outlier*), periode parsial, serta kategori baru & batch terlambat.

## Struktur Folder
```text
dashboard_ekraf_sumedang_py/
├── .streamlit/
│   └── config.toml      # Konfigurasi tema Streamlit
├── .gitignore           # Daftar file/folder yang diabaikan Git
├── app.py               # Kode utama aplikasi Streamlit
├── requirements.txt     # Daftar dependensi Python
└── README.md            # Dokumentasi & panduan menjalankan
```

## Cara Menjalankan Secara Lokal (VS Code)
1. Pastikan Python 3.9+ sudah terpasang.
2. Buat dan aktifkan *virtual environment* di terminal VS Code:
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Pasang dependensi:
   ```powershell
   python -m pip install -r requirements.txt
   ```
4. Jalankan aplikasi:
   ```powershell
   python -m streamlit run app.py
   ```
5. Aplikasi akan terbuka di browser pada `http://localhost:8501`.

## Cara Deploy ke Streamlit Community Cloud
1. *Push* seluruh berkas (kecuali `.venv/`) ke repositori GitHub publik.
2. Buka [share.streamlit.io](https://share.streamlit.io) dan masuk dengan akun GitHub.
3. Klik **Create app** / **New app**, lalu pilih:
   - **Repository:** `<username>/dashboard-ekraf-sumedang-kelompok5`
   - **Branch:** `main`
   - **Main file path:** `app.py`
4. Klik **Deploy!** hingga tautan publik (`https://....streamlit.app`) aktif.