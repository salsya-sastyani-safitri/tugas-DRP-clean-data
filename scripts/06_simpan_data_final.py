# 06. MENYIMPAN DATASET FINAL

import pandas as pd
from pathlib import Path

# Menentukan lokasi folder utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# Menentukan lokasi file input dan output
file_input = BASE_DIR / "data" / "processed" / "05_data_tervalidasi.csv"
folder_output = BASE_DIR / "data" / "processed"

# Membaca dataset yang sudah divalidasi
data = pd.read_csv(file_input)

# Menyimpan dataset final hasil data cleaning
file_output = folder_output / "IMDB-Movie-Data_Cleaned_Final.csv"
data.to_csv(file_output, index=False)

# Menampilkan informasi dataset final
print("===== DATASET FINAL =====")
print("Jumlah baris:", data.shape[0])
print("Jumlah kolom:", data.shape[1])
print("Jumlah missing value:", data.isna().sum().sum())
print("Jumlah data duplikat:", data.duplicated().sum())

print("\nDataset final berhasil disimpan!")
print("Lokasi:", file_output)