# Deskripsi Proyek
Proyek ini merupakan tugas pengolahan data menggunakan Python dan Pandas.
Dataset yang digunakan adalah IMDB-Movie-Data.csv yang berisi informasi
mengenai 1.000 film, dengan 12 kolom.

Proyek ini bertujuan untuk melakukan pemeriksaan, pembersihan,
dan validasi data agar menghasilkan dataset yang lebih bersih dan siap
digunakan untuk analisis lebih lanjut.

# Tools yang Digunakan
- Python
- Pandas
- Visual Studio Code

# Tahapan Pengolahan Data
1. EDA (Exploratory Data Analysis).
2. Menghapus data duplikat.
3. Standarisasi teks menggunakan `str.strip()` dan `str.title()`.
4. Menangani missing value menggunakan median.
5. Deteksi outlier menggunakan metode IQR.
6. Validasi data.
7. Menyimpan dataset final.

# Hasil Data Cleaning
- Jumlah data: 1.000 baris dan 12 kolom.
- Missing value: 0.
- Data duplikat: 0.
- Kandidat outlier pada kolom Rating: 19.

# Output
Dataset final disimpan dalam folder `data/processed/` dengan nama:

`IMDB-Movie-Data_Cleaned_Final.csv`

## Analisis Data IMDb (Tugas 3)

Analisis dilakukan menggunakan Python dan Pandas terhadap dataset IMDb yang telah dibersihkan.

Tahap menganalisisnya :
Persiapan dan pembacaan dataset.

a. Pemetaan kolom berdasarkan waktu, angka, kategori, dan identitas.
b. Pembuatan kolom turunan.
c. Perhitungan KPI.
d. Pengelompokan data berdasarkan genre.
e. Analisis tren tahunan dan peringkat film.