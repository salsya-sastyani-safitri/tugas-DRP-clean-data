# TUGAS 3 - ANALISIS DATA IMDb

#PERSIAPAN DATA SET
import pandas as pd
from pathlib import Path

# MENENTUKAN LOKASI FOLDER PROYEK
BASE_DIR = Path(__file__).resolve().parent

# MENENTUKAN LOKASI DATASET
file_input = BASE_DIR / "data" / "processed" / "IMDB-Movie-Data_Cleaned_Final.csv"

# MEMBACA DATASET
data = pd.read_csv(file_input)

# MEMERIKSA DATASET
print("=== INFORMASI DATASET ===")
print("Jumlah baris:", data.shape[0])
print("Jumlah kolom:", data.shape[1])

print("\n===== LIMA DATA PERTAMA =====")
print(data.head())

print("\n===== INFORMASI TIPE DATA =====")
data.info()

# 2. PEMETAAN KOLOM
# Mengelompokkan kolom berdasarkan perannya dalam analisis

kolom_waktu = ["Year"]

kolom_angka = [
    "Runtime (Minutes)",
    "Rating",
    "Votes",
    "Revenue (Millions)",
    "Metascore"]

kolom_kategori = [
    "Genre",
    "Director",
    "Actors",
    "Description"]

kolom_identitas = [
    "Rank",
    "Title"]

# Menampilkan hasil pemetaan kolom

print("\n===== PEMETAAN KOLOM DATASET =====")

print("\nKolom Waktu:")
print(kolom_waktu)

print("\nKolom Angka:")
print(kolom_angka)

print("\nKolom Kategori:")
print(kolom_kategori)

print("\nKolom Identitas:")
print(kolom_identitas)

# 3. MEMBUAT KOLOM TURUNAN
# Membuat kolom baru berdasarkan tahun rilis
data["Tahun_Rilis"] = data["Year"]

# Mengelompokkan tahun rilis menjadi 4 kelompok
data["Kelompok_Tahun"] = pd.cut(
    data["Year"],
    bins=4,
    labels=["Kelompok 1", "Kelompok 2", "Kelompok 3", "Kelompok 4"])

#hasil kolom turunan
print("\n===== JUMLAH FILM PER KELOMPOK TAHUN =====")
print(data["Kelompok_Tahun"].value_counts().sort_index())

# Menampilkan jumlah film dalam setiap kelompok
print("\n===== JUMLAH FILM PER KELOMPOK TAHUN =====")
print(data["Kelompok_Tahun"].value_counts().sort_index())

# 4. MENGITUNG KPI
# Membuat folder khusus untuk menyimpan hasil analisis
folder_output = BASE_DIR / "hasil_analisis"
folder_output.mkdir(parents=True, exist_ok=True)

# Menghitung lima KPI utama
total_film = len(data)
rata_rating = data["Rating"].mean()
rata_durasi = data["Runtime (Minutes)"].mean()
rata_pendapatan = data["Revenue (Millions)"].mean()
total_votes = data["Votes"].sum()

# Menggabungkan hasil KPI ke dalam sebuah tabel
hasil_kpi = pd.DataFrame({
    "KPI": [
        "Total Film",
        "Rata-rata Rating",
        "Rata-rata Durasi (Menit)",
        "Rata-rata Pendapatan (Juta USD)",
        "Total Votes"
    ],
    "Nilai": [
        total_film,
        rata_rating,
        rata_durasi,
        rata_pendapatan,
        total_votes]})

# hasil KPI
print("\n===== HASIL PERHITUNGAN KPI =====")
print(hasil_kpi)

# Menyimpan hasil KPI ke CSV
file_kpi = folder_output / "01_hasil_kpi.csv"
hasil_kpi.to_csv(file_kpi, index=False)

print("\nHasil KPI berhasil disimpan!")
print("Lokasi:", file_kpi)

# 5. PENGELOMPOKAN DATA
# Memisahkan genre yang memiliki lebih dari satu kategori
data_genre = data.copy()

data_genre["Genre"] = data_genre["Genre"].str.split(",")

# Memisahkan setiap genre menjadi baris tersendiri
data_genre = data_genre.explode("Genre")

# Menghapus spasi berlebih pada nama genre
data_genre["Genre"] = data_genre["Genre"].str.strip()

# Menghitung jumlah film per genre
jumlah_film_genre = (
    data_genre.groupby("Genre")
    .size()
    .reset_index(name="Jumlah_Film")
    .sort_values(by="Jumlah_Film", ascending=False))

# Menghitung rata-rata rating dan pendapatan per genre
performa_genre = (
    data_genre.groupby("Genre")
    .agg(
        Rata_Rating=("Rating", "mean"),
        Rata_Pendapatan=("Revenue (Millions)", "mean")
    )
    .reset_index()
    .sort_values(by="Rata_Rating", ascending=False))

# Menampilkan hasil grouping
print("\n===== JUMLAH FILM PER GENRE =====")
print(jumlah_film_genre)

print("\n===== PERFORMA SETIAP GENRE =====")
print(performa_genre)

# Menyimpan hasil grouping ke CSV
jumlah_film_genre.to_csv(
    folder_output / "02_jumlah_film_per_genre.csv",
    index=False)

performa_genre.to_csv(
    folder_output / "03_performa_genre.csv",
    index=False)

print("\nHasil grouping berhasil disimpan!")

# 6. ANALISIS TREN DAN PERINGKAT FILM
# Menghitung jumlah film setiap tahun
tren_tahunan = (
    data.groupby("Year")
    .size()
    .reset_index(name="Jumlah_Film")
    .sort_values("Year"))

# Menghitung pertumbuhan jumlah film dalam persen
tren_tahunan["Pertumbuhan_Persen"] = (
    tren_tahunan["Jumlah_Film"].pct_change() * 100)

#Mencari tahun dengan jumlah film terbanyak
tahun_tertinggi = tren_tahunan.loc[
    tren_tahunan["Jumlah_Film"].idxmax()]

# Mencari film dengan rating tertinggi
film_rating_tertinggi = data.loc[
    data["Rating"].idxmax(),
    ["Title", "Year", "Rating"]]

# Mencari film dengan pendapatan tertinggi
film_pendapatan_tertinggi = data.loc[
    data["Revenue (Millions)"].idxmax(),
    ["Title", "Year", "Revenue (Millions)"]]

# Menampilkan hasil analisis
print("\n===== TREN JUMLAH FILM PER TAHUN =====")
print(tren_tahunan)

print("\n===== TAHUN DENGAN JUMLAH FILM TERBANYAK =====")
print(tahun_tertinggi)

print("\n===== FILM DENGAN RATING TERTINGGI =====")
print(film_rating_tertinggi)

print("\n===== FILM DENGAN PENDAPATAN TERTINGGI =====")
print(film_pendapatan_tertinggi)

# Menyimpan hasil analisis ke CSV
tren_tahunan.to_csv(
    folder_output / "04_tren_film_tahunan.csv",
    index=False)

film_rating_tertinggi.to_frame().T.to_csv(
    folder_output / "05_film_rating_tertinggi.csv",
    index=False)

film_pendapatan_tertinggi.to_frame().T.to_csv(
    folder_output / "06_film_pendapatan_tertinggi.csv",
    index=False)

print("\nHasil analisis tren dan peringkat berhasil disimpan!")
