# 02. STANDARISASI TEKS

import pandas as pd
from pathlib import Path

# Menentukan lokasi folder utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# Menentukan lokasi file input dan folder output
file_input = BASE_DIR / "data" / "processed" / "01_data_tanpa_duplikat.csv"
folder_output = BASE_DIR / "data" / "processed"

# Membaca dataset tanpa duplikat
data = pd.read_csv(file_input)

# Memilih kolom yang berisi data teks
kolom_teks = data.select_dtypes(include="object").columns

# Menghilangkan spasi berlebih dan menyeragamkan huruf kapital
for kolom in kolom_teks:
    data[kolom] = data[kolom].str.strip().str.title()

# Menampilkan contoh hasil standarisasi
print("===== HASIL STANDARISASI TEKS =====")
print(data[kolom_teks].head())

# Menyimpan dataset hasil standarisasi
file_output = folder_output / "02_data_teks_standar.csv"
data.to_csv(file_output, index=False)

print("\nData berhasil distandarisasi!")
print("Lokasi:", file_output)