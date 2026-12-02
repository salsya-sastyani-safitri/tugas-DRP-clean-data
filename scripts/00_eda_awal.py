# =====================================================
# 00. INITIAL EXPLORATORY DATA ANALYSIS (EDA)
# Dataset: IMDB Movie Data
# =====================================================

# 1. Mengimpor library pandas dan pathlib
import pandas as pd
from pathlib import Path

# 2. Menentukan lokasi folder utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# 3. Menentukan lokasi dataset mentah
file_input = BASE_DIR / "data" / "raw" / "IMDB-Movie-Data.csv"

# 4. Menentukan lokasi penyimpanan hasil
folder_output = BASE_DIR / "data" / "processed"
folder_output.mkdir(parents=True, exist_ok=True)

# 5. Membaca dataset mentah
data = pd.read_csv(file_input)

# 6. Memeriksa ukuran dataset
print("===== UKURAN DATASET =====")
print("Jumlah baris dan kolom:", data.shape)

# 7. Menampilkan lima data pertama
print("\n===== LIMA DATA PERTAMA =====")
print(data.head())

# 8. Memeriksa informasi dataset
print("\n===== INFORMASI DATASET =====")
data.info()

# 9. Memeriksa jumlah missing value
print("\n===== MISSING VALUE =====")
print(data.isna().sum())

# 10. Memeriksa persentase missing value
print("\n===== PERSENTASE MISSING VALUE =====")
print((data.isna().sum() / len(data)) * 100)

# 11. Memeriksa jumlah data duplikat
print("\n===== DATA DUPLIKAT =====")
print("Jumlah duplikat:", data.duplicated().sum())

# 12. Melihat statistik deskriptif numerik
print("\n===== STATISTIK DESKRIPTIF NUMERIK =====")
print(data.describe())

# 13. Melihat statistik deskriptif kategorikal
print("\n===== STATISTIK DESKRIPTIF KATEGORIKAL =====")
print(data.describe(include="object"))

# 14. Menyimpan salinan dataset awal sebagai baseline
file_output = folder_output / "00_data_awal.csv"
data.to_csv(file_output, index=False)

print("\nDataset awal berhasil disimpan!")
print("Lokasi:", file_output)