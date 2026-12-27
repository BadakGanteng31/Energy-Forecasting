import numpy as np
import pandas as pd

TARGET = "ALLSKY_SFC_SW_DWN"
CUACA = ["T2M", "RH2M", "WS2M", "PRECTOTCORR", "PS"]


def buat_fitur(df):
    fitur = pd.DataFrame(index=df.index)

    # Radiasi hari-hari sebelumnya
    for hari in [1, 2, 3, 7]:
        fitur[f"radiasi_lag{hari}"] = df[TARGET].shift(hari)

    # Rata-rata radiasi 7 dan 30 hari terakhir, tidak termasuk hari ini
    fitur["radiasi_rata7"] = df[TARGET].shift(1).rolling(7).mean()
    fitur["radiasi_rata30"] = df[TARGET].shift(1).rolling(30).mean()

    # Cuaca kemarin
    for kolom in CUACA:
        fitur[f"{kolom}_lag1"] = df[kolom].shift(1)

    # Posisi hari dalam setahun, supaya 31 Des dan 1 Jan dianggap berdekatan
    sudut = 2 * np.pi * df.index.dayofyear / 365.25
    fitur["musim_sin"] = np.sin(sudut)
    fitur["musim_cos"] = np.cos(sudut)

    return fitur