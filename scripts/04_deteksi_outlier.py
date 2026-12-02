# 04. DETEKSI OUTLIER MENGGUNAKAN METODE IQR

import pandas as pd
from pathlib import Path

# Menentukan lokasi folder utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# Menentukan lokasi file input dan folder output
file_input = BASE_DIR / "data" / "processed" / "03_data_tanpa_missing.csv"
folder_output = BASE_DIR / "data" / "processed"

# Membaca dataset tanpa missing value
data = pd.read_csv(file_input)

# Memilih kolom yang akan diperiksa
kolom = "Rating"

# Menghitung kuartil pertama dan ketiga
Q1 = data[kolom].quantile(0.25)
Q3 = data[kolom].quantile(0.75)

# Menghitung Interquartile Range (IQR)
IQR = Q3 - Q1

# Menentukan batas bawah dan batas atas
batas_bawah = Q1 - (1.5 * IQR)
batas_atas = Q3 + (1.5 * IQR)

# Mengidentifikasi kandidat outlier
outlier = data[
    (data[kolom] < batas_bawah) |
    (data[kolom] > batas_atas)
]

# Menampilkan hasil deteksi outlier
print("===== HASIL DETEKSI OUTLIER =====")
print("Kolom yang diperiksa:", kolom)
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Batas bawah:", batas_bawah)
print("Batas atas:", batas_atas)
print("Jumlah kandidat outlier:", len(outlier))

# Menampilkan contoh data yang terdeteksi
print("\n===== CONTOH DATA OUTLIER =====")
print(outlier[["Title", kolom]].head(10))

# Menyimpan hasil deteksi outlier
file_output = folder_output / "04_hasil_deteksi_outlier.csv"
outlier.to_csv(file_output, index=False)

print("\nHasil deteksi outlier berhasil disimpan!")
print("Lokasi:", file_output)