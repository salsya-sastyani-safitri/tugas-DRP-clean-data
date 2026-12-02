# 01. MENGHAPUS DATA DUPLIKAT

import pandas as pd
from pathlib import Path

# Menentukan lokasi folder utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# Menentukan lokasi file input dan folder output
file_input = BASE_DIR / "data" / "processed" / "00_data_awal.csv"
folder_output = BASE_DIR / "data" / "processed"

# Membaca dataset hasil EDA awal
data = pd.read_csv(file_input)

# Menampilkan jumlah data sebelum penghapusan duplikat
print("Jumlah baris sebelum:", len(data))
print("Jumlah data duplikat:", data.duplicated().sum())

# Menghapus baris yang terduplikasi
data = data.drop_duplicates()

# Menampilkan jumlah data setelah penghapusan
print("Jumlah baris setelah:", len(data))

# Menyimpan dataset hasil penghapusan duplikat
file_output = folder_output / "01_data_tanpa_duplikat.csv"
data.to_csv(file_output, index=False)

print("\nData berhasil disimpan!")
print("Lokasi:", file_output)