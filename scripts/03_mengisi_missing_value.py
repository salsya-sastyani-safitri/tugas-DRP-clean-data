# 03. PENANGANAN MISSING VALUE

import pandas as pd
from pathlib import Path

# Menentukan lokasi folder utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# Menentukan lokasi file input dan folder output
file_input = BASE_DIR / "data" / "processed" / "02_data_teks_standar.csv"
folder_output = BASE_DIR / "data" / "processed"

# Membaca dataset hasil standarisasi teks
data = pd.read_csv(file_input)

# Menampilkan jumlah missing value sebelum penanganan
print("===== MISSING VALUE SEBELUM PENANGANAN =====")
print(data.isna().sum())

# Menentukan kolom yang memiliki missing value
kolom_missing = ["Revenue (Millions)", "Metascore"]

# Mengisi missing value menggunakan nilai median
for kolom in kolom_missing:
    median = data[kolom].median()
    data[kolom] = data[kolom].fillna(median)

    print("\nKolom:", kolom)
    print("Nilai median:", median)

# Memeriksa kembali missing value setelah penanganan
print("\n===== MISSING VALUE SETELAH PENANGANAN =====")
print(data.isna().sum())

# Menyimpan dataset hasil penanganan missing value
file_output = folder_output / "03_data_tanpa_missing.csv"
data.to_csv(file_output, index=False)


print("\nData berhasil disimpan!")
print("Lokasi:", file_output)
