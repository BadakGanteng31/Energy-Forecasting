# Peramalan Radiasi Matahari Harian di Jakarta

Perbandingan Linear Regression, Random Forest, dan XGBoost untuk meramal
radiasi matahari harian memakai data sampai sehari sebelumnya.

- **Data:** NASA POWER, Jakarta, 2015-2025 (4018 hari)
- **Data latih:** 2015-2023, **data uji:** 2024-2025

| Model | MAE | RMSE | R² |
|---|---|---|---|
| Baseline (kemarin) | 0,731 | 0,978 | -0,186 |
| Baseline (musiman) | 0,657 | 0,880 | 0,041 |
| Linear Regression | 0,590 | 0,787 | 0,232 |
| Random Forest | 0,594 | 0,796 | 0,214 |
| XGBoost | 0,587 | 0,786 | 0,233 |

## Cara menjalankan

```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python ambil_data.py
```

1. Jalankan semua sel secara berurutan di `eda.ipynb`, `model.ipynb`, `analisis.ipynb`, `tuning.ipynb`, `uji_selisih.ipynb`, dan `kelompok_fitur.ipynb`.
2. Jalankan demo: `python -m streamlit run demo.py`

