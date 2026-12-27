import requests
import pandas as pd

URL = "https://power.larc.nasa.gov/api/temporal/daily/point"

params = {
    "parameters": "ALLSKY_SFC_SW_DWN,T2M,RH2M,WS2M,PRECTOTCORR,PS",
    "community": "RE",
    "latitude": -6.2,
    "longitude": 106.8,
    "start": "20150101",
    "end": "20251231",
    "format": "JSON",
}

respons = requests.get(URL, params=params, timeout=120)
respons.raise_for_status()

data = respons.json()["properties"]["parameter"]
df = pd.DataFrame(data)
df.index = pd.to_datetime(df.index, format="%Y%m%d")
df.index.name = "tanggal"

# NASA POWER memakai -999 untuk data yang kosong
df = df.replace(-999, float("nan"))

df.to_csv("data/radiasi_jakarta.csv")
print(df.head())
print("Jumlah baris:", len(df))
print("Data kosong:", df.isna().sum().sum())