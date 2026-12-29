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
| Random Forest | 0,600 | 0,802 | 0,202 |
| XGBoost | 0,589 | 0,792 | 0,222 |

## Cara menjalankan

```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python ambil_data.py
```

1. Jalankan semua sel di `eda.ipynb`, `model.ipynb`, lalu `analisis.ipynb`.
2. Jalankan demo: `python -m streamlit run demo.py`

Pengerjaan proyek ini dibantu LLM (Claude).