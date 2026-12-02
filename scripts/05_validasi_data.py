# 05. VALIDASI DATA

import pandas as pd
from pathlib import Path

# Menentukan lokasi folder utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# Menentukan lokasi file input dan folder output
file_input = BASE_DIR / "data" / "processed" / "03_data_tanpa_missing.csv"
folder_output = BASE_DIR / "data" / "processed"

# Membaca dataset hasil data cleaning
data = pd.read_csv(file_input)

# 1. Memeriksa ukuran dataset
print("===== UKURAN DATASET =====")
print("Jumlah baris:", data.shape[0])
print("Jumlah kolom:", data.shape[1])

# 2. Memeriksa missing value
print("\n===== VALIDASI MISSING VALUE =====")
print(data.isna().sum())
print("Total missing value:", data.isna().sum().sum())

# 3. Memeriksa data duplikat
print("\n===== VALIDASI DATA DUPLIKAT =====")
print("Jumlah duplikat:", data.duplicated().sum())

# 4. Memeriksa tipe data setiap kolom
print("\n===== TIPE DATA =====")
print(data.dtypes)

# 5. Memeriksa rentang nilai numerik
print("\n===== RENTANG NILAI NUMERIK =====")
print(data.describe())

# 6. Memeriksa rentang Rating
print("\n===== VALIDASI RATING =====")
print("Rating minimum:", data["Rating"].min())
print("Rating maksimum:", data["Rating"].max())

# Menyimpan dataset hasil validasi
file_output = folder_output / "05_data_tervalidasi.csv"
data.to_csv(file_output, index=False)

print("\nValidasi data selesai!")
print("Lokasi:", file_output)