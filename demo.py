import joblib
import pandas as pd
import streamlit as st

from fitur import buat_fitur, TARGET

st.title("Peramalan Radiasi Matahari Jakarta")
st.write("Pilih tanggal, lalu model menebak radiasinya dari data sampai sehari sebelumnya.")

df = pd.read_csv("data/radiasi_jakarta.csv", index_col="tanggal", parse_dates=True)
model = joblib.load("data/model_akhir.joblib")

# Tambah satu hari setelah data terakhir, supaya bisa meramal hari yang belum ada datanya
besok = df.index.max() + pd.Timedelta(days=1)
df.loc[besok] = float("nan")

nama = st.selectbox("Model", list(model))
tanggal = st.date_input(
    "Tanggal",
    value=pd.Timestamp("2025-09-15"),
    min_value=pd.Timestamp("2024-01-01"),
    max_value=besok,
)
tanggal = pd.Timestamp(tanggal)

X = buat_fitur(df)
prediksi = float(model[nama].predict(X.loc[[tanggal]])[0])
asli = df.loc[tanggal, TARGET]

kiri, tengah, kanan = st.columns(3)
kiri.metric("Prediksi (kWh/m²)", f"{prediksi:.2f}")
if pd.isna(asli):
    tengah.metric("Asli (kWh/m²)", "belum ada")
else:
    tengah.metric("Asli (kWh/m²)", f"{asli:.2f}")
    kanan.metric("Meleset", f"{abs(prediksi - asli):.2f}")

st.subheader("Radiasi 30 hari sebelumnya")
riwayat = df.loc[tanggal - pd.Timedelta(days=30): tanggal - pd.Timedelta(days=1), TARGET]
st.line_chart(riwayat, y_label="kWh/m² per hari")

st.subheader("Hasil di data uji 2024-2025")
st.dataframe(pd.read_csv("data/hasil_akhir.csv").round(3), hide_index=True)