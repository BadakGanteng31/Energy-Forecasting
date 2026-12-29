# Peramalan Radiasi Matahari Harian di Jakarta

Proyek ini mencoba menjawab satu pertanyaan: kalau kita cuma punya data sampai kemarin, seberapa tepat radiasi matahari hari ini bisa ditebak?

Saya membandingkan tiga model, yaitu Linear Regression, Random Forest, dan XGBoost. Ketiganya juga dibandingkan dengan tiga tebakan sederhana (baseline), supaya kelihatan apakah modelnya memang berguna.

Dibuat oleh Deftrian Dwi Wicaksana untuk rekrutasi Lab I-SMILE, sub-topik Environmental / Energy Forecasting.

## Data

Data diambil dari [NASA POWER](https://power.larc.nasa.gov/) untuk titik Jakarta (lintang -6,2, bujur 106,8), harian dari 1 Januari 2015 sampai 31 Desember 2025. Totalnya 4.018 hari dan tidak ada nilai yang kosong.

| Kolom | Arti |
|---|---|
| `ALLSKY_SFC_SW_DWN` | radiasi matahari, kWh/m²/hari (yang diramal) |
| `T2M` | suhu udara, °C |
| `RH2M` | kelembapan, % |
| `WS2M` | kecepatan angin, m/s |
| `PRECTOTCORR` | curah hujan, mm/hari |
| `PS` | tekanan udara, kPa |

## Cara kerjanya

1. Dari data itu dibuat 13 fitur: radiasi beberapa hari sebelumnya, rata-rata 7 dan 30 hari terakhir, cuaca kemarin, dan posisi hari dalam setahun. Cuaca hari ini tidak dipakai karena saat meramal memang belum diketahui.
2. Data dibagi menurut waktu. Model belajar dari 2015-2023, lalu diuji di 2024-2025.
3. Pengaturan Random Forest dan XGBoost dipilih dengan validasi urut waktu, hanya memakai data latih.

## Hasil di data uji 2024-2025

| Model | MAE | RMSE | R² |
|---|---|---|---|
| Baseline (sama dengan kemarin) | 0,731 | 0,978 | -0,186 |
| Baseline (rata-rata musiman) | 0,657 | 0,880 | 0,041 |
| Baseline (gabungan) | 0,600 | 0,813 | 0,181 |
| Linear Regression | 0,590 | 0,787 | 0,232 |
| Random Forest | 0,594 | 0,796 | 0,214 |
| XGBoost | 0,587 | 0,786 | 0,233 |

MAE dan RMSE dalam kWh/m²/hari, makin kecil makin bagus. Baseline gabungan adalah rata-rata musiman ditambah sebagian simpangan kemarin, dan ini pembanding utamanya.

Yang saya temukan:

- RMSE Linear Regression dan XGBoost sekitar 3% lebih kecil dari baseline gabungan. Random Forest 2% lebih kecil, tetapi belum terbukti beda. Terhadap baseline musiman, ketiganya 9-11% lebih baik.
- Saat pengujian diulang untuk setiap tahun 2018-2025, ketiga model lebih baik dari baseline gabungan di semua tahun, rata-rata sekitar 4%. Model terbaiknya berganti-ganti.
- Linear Regression tidak terbukti kalah dari Random Forest maupun XGBoost, padahal paling sederhana.
- Skor ini mengandaikan data kemarin sudah tersedia. Data NASA POWER terlambat beberapa hari, dan dengan data yang terlambat R² turun dari sekitar 0,2 ke sekitar 0,1.
- Model paling sering meleset di musim hujan, dan di hari yang sangat redup atau sangat terang.
- Yang kurang adalah informasinya. Waktu cuaca hari ini ikut dimasukkan sebagai percobaan, R² naik dari sekitar 0,2 ke 0,4.

![R² saat kelompok fitur ditambah satu per satu](grafik/9_kelompok_fitur.png)

## Isi repo

| File | Isi |
|---|---|
| `energy_forecasting_lengkap.ipynb` | semua langkah dalam satu notebook, mulai dari sini |
| `ambil_data.py` | mengunduh data dari NASA POWER |
| `fitur.py` | membuat fitur, dipakai notebook dan demo |
| `demo.py` | demo Streamlit |
| `eda.ipynb` | melihat pola data |
| `model.ipynb` | melatih model dengan pengaturan awal |
| `analisis.ipynb` | baseline musiman, error per bulan, pengaruh fitur |
| `tuning.ipynb` | mencari pengaturan model |
| `uji_selisih.ipynb` | mengecek apakah beda skor antar model nyata |
| `kelompok_fitur.ipynb` | mengecek data mana yang paling membantu |
| `requirements.txt` | daftar library dan versinya |
| `data/`, `grafik/`, `hasil/` | data, tabel hasil, dan gambar |

## Cara menjalankan (Windows)

Butuh Python 3.12 ke atas. Jalankan di Command Prompt, dari dalam folder proyek:

```bat
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

**Notebook.** Buka `energy_forecasting_lengkap.ipynb` di VS Code, pilih kernel `.venv`, lalu klik Run All. Waktunya sekitar 2 menit.

**Demo.** Model dan datanya sudah ada di repo, jadi bisa langsung dijalankan:

```bat
python -m streamlit run demo.py
```

Pilih tanggal dan model, lalu demo menampilkan prediksi dan nilai aslinya. Versi library sudah dikunci di `requirements.txt`. Kalau memakai versi lain dan modelnya gagal dibuka, jalankan ulang `model.ipynb`, lalu `tuning.ipynb`.

## Keterbatasan

- R² masih sekitar 0,2, jadi sebagian besar naik-turun harian belum tertangkap.
- Data NASA POWER mewakili area yang luas, bukan hasil alat ukur di satu titik.
- Data NASA POWER terlambat 5-7 hari untuk radiasi dan sekitar 2 hari untuk cuaca, jadi ramalan ini belum siap dipakai harian.
- Baru dicoba untuk Jakarta dan untuk ramalan satu hari.

Langkah berikutnya yang paling masuk akal adalah menambahkan prakiraan cuaca untuk hari yang diramal.

## Referensi

- NASA Langley Research Center. NASA POWER Data v10. https://power.larc.nasa.gov/
- Breiman, L. (2001). Random Forests. *Machine Learning*, 45, 5-32.
- Chen, T., & Guestrin, C. (2016). XGBoost: A Scalable Tree Boosting System. *KDD 2016*.
- Yang, D. (2019). Standard of reference in operational day-ahead deterministic solar forecasting. *Journal of Renewable and Sustainable Energy*, 11(5), 053702.
- Pedregosa, F., dkk. (2011). Scikit-learn: Machine Learning in Python. *JMLR*, 12, 2825-2830.

Saya memakai Claude sebagai alat bantu untuk menulis kode dan teks. Semua kode saya jalankan sendiri di laptop.
