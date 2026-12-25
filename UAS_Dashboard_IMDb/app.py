# ==========================================
# DASHBOARD ANALISIS DATA FILM IMDb
# UAS - PYTHON STREAMLIT
# ==========================================

import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="IMDb Movie Analytics",
    page_icon="🎬",
    layout="wide"
)

# ==========================================
# 2. MEMBACA DATASET
# ==========================================

@st.cache_data
def load_data():
    df = pd.read_csv(
        "UAS_Dashboard_IMDb/data/IMDB-Movie-Data_Cleaned_Final.csv"
    )

    df.columns = df.columns.str.strip()

    # Mengubah kolom numerik
    numeric_columns = [
        "Year",
        "Runtime (Minutes)",
        "Rating",
        "Votes",
        "Revenue (Millions)",
        "Metascore"
    ]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            )

    return df


try:
    df = load_data()

except Exception as e:
    st.error(f"Gagal membaca dataset: {e}")
    st.stop()


# Memastikan kolom utama tersedia
required_columns = [
    "Title", "Genre", "Year", "Rating",
    "Runtime (Minutes)", "Votes",
    "Revenue (Millions)"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error(
        f"Kolom berikut tidak ditemukan: {missing_columns}"
    )
    st.stop()


# ==========================================
# 3. MENYIAPKAN DATA
# ==========================================

df["Genre"] = df["Genre"].fillna("Unknown")

df["Genre_List"] = df["Genre"].apply(
    lambda x: [
        genre.strip()
        for genre in str(x).split(",")
        if genre.strip()
    ]
)

df["Year"] = df["Year"].astype("Int64")

# ==========================================
# 4. HEADER DASHBOARD
# ==========================================

st.title("🎬 IMDb Movie Analytics Dashboard")

st.markdown("""
Dashboard interaktif untuk menganalisis karakteristik,
popularitas, rating, dan pendapatan film berdasarkan
dataset IMDb yang telah melalui proses data cleaning.
""")

st.divider()


# ==========================================
# 5. SIDEBAR FILTER
# ==========================================

st.sidebar.title("🎛️ Filter Data")

min_year = int(df["Year"].min())
max_year = int(df["Year"].max())

selected_year = st.sidebar.slider(
    "Pilih Rentang Tahun",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

all_genres = sorted(
    set(
        genre
        for genres in df["Genre_List"]
        for genre in genres
    )
)

selected_genres = st.sidebar.multiselect(
    "Pilih Genre",
    options=all_genres,
    default=all_genres
)

min_rating = float(df["Rating"].min())
max_rating = float(df["Rating"].max())

selected_rating = st.sidebar.slider(
    "Rentang Rating IMDb",
    min_value=min_rating,
    max_value=max_rating,
    value=(min_rating, max_rating)
)

st.sidebar.divider()

st.sidebar.info(
    "Gunakan filter untuk mengeksplorasi "
    "data film berdasarkan tahun, genre, dan rating."
)


# ==========================================
# 6. FILTER DATA
# ==========================================

filtered_df = df[
    (df["Year"] >= selected_year[0]) &
    (df["Year"] <= selected_year[1]) &
    (df["Rating"] >= selected_rating[0]) &
    (df["Rating"] <= selected_rating[1])
].copy()

if selected_genres:
    filtered_df = filtered_df[
        filtered_df["Genre_List"].apply(
            lambda genres: any(
                genre in selected_genres
                for genre in genres
            )
        )
    ]
else:
    filtered_df = filtered_df.iloc[0:0]


# ==========================================
# 7. KPI DASHBOARD
# ==========================================

st.subheader("📊 Ringkasan Statistik Film")

total_movies = len(filtered_df)

avg_rating = (
    filtered_df["Rating"].mean()
    if total_movies > 0 else 0
)

avg_runtime = (
    filtered_df["Runtime (Minutes)"].mean()
    if total_movies > 0 else 0
)

# Revenue 0 tidak dihitung sebagai pendapatan tercatat
revenue_data = filtered_df[
    filtered_df["Revenue (Millions)"] > 0
]

total_revenue = revenue_data[
    "Revenue (Millions)"
].sum()

k1, k2, k3, k4 = st.columns(4)

k1.metric(
    "🎥 Total Film",
    f"{total_movies:,}"
)

k2.metric(
    "⭐ Rata-rata Rating",
    f"{avg_rating:.2f}" if total_movies else "-"
)

k3.metric(
    "⏱️ Rata-rata Durasi",
    f"{avg_runtime:.1f} menit" if total_movies else "-"
)

k4.metric(
    "💰 Total Revenue",
    f"${total_revenue:,.2f} juta"
)

st.caption(
    "Revenue dihitung dari nilai positif yang tercatat. "
    "Nilai nol tidak dianggap sebagai pendapatan aktual."
)

st.divider()


if filtered_df.empty:

    st.warning(
        "Tidak ada data yang sesuai dengan filter. "
        "Silakan ubah pilihan filter."
    )
    st.stop()


# ==========================================
# 8. ANALISIS GENRE
# ==========================================

st.header("🎭 Analisis Genre Film")

st.markdown(
    "**Pertanyaan analisis:** "
    "Genre apa yang paling banyak diproduksi "
    "dan genre apa yang memiliki rating terbaik?"
)

genre_df = filtered_df.explode("Genre_List")

genre_analysis = (
    genre_df.groupby("Genre_List")
    .agg(
        Jumlah_Film=("Title", "count"),
        Rata_Rating=("Rating", "mean")
    )
    .reset_index()
    .sort_values("Jumlah_Film", ascending=False)
)

col1, col2 = st.columns(2)

with col1:

    fig_genre = px.bar(
        genre_analysis.head(10),
        x="Jumlah_Film",
        y="Genre_List",
        orientation="h",
        title="10 Genre dengan Jumlah Film Terbanyak",
        labels={
            "Genre_List": "Genre",
            "Jumlah_Film": "Jumlah Film"
        },
        color="Jumlah_Film",
        color_continuous_scale="Blues"
    )

    fig_genre.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(
        fig_genre,
        use_container_width=True
    )


with col2:

    fig_rating = px.bar(
        genre_analysis.sort_values(
            "Rata_Rating", ascending=False
        ).head(10),
        x="Genre_List",
        y="Rata_Rating",
        title="10 Genre dengan Rata-rata Rating Tertinggi",
        labels={
            "Genre_List": "Genre",
            "Rata_Rating": "Rata-rata Rating"
        },
        color="Rata_Rating",
        color_continuous_scale="Viridis"
    )

    st.plotly_chart(
        fig_rating,
        use_container_width=True
    )


if not genre_analysis.empty:

    best_genre = genre_analysis.loc[
        genre_analysis["Rata_Rating"].idxmax()
    ]

    most_genre = genre_analysis.loc[
        genre_analysis["Jumlah_Film"].idxmax()
    ]

    st.info(
        f"💡 **Insight:** Genre dengan jumlah film terbanyak "
        f"adalah {most_genre['Genre_List']} "
        f"({most_genre['Jumlah_Film']} film). "
        f"Genre dengan rata-rata rating tertinggi adalah "
        f"{best_genre['Genre_List']} "
        f"({best_genre['Rata_Rating']:.2f})."
    )


st.divider()


# ==========================================
# 9. ANALISIS TREN TAHUNAN
# ==========================================

st.header("📅 Analisis Tren Film Tahunan")

st.markdown(
    "**Pertanyaan analisis:** "
    "Bagaimana perkembangan jumlah produksi film "
    "dan rata-rata rating berdasarkan tahun?"
)

year_analysis = (
    filtered_df.groupby("Year")
    .agg(
        Jumlah_Film=("Title", "count"),
        Rata_Rating=("Rating", "mean")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:

    fig_year = px.line(
        year_analysis,
        x="Year",
        y="Jumlah_Film",
        markers=True,
        title="Tren Jumlah Film Berdasarkan Tahun",
        labels={
            "Year": "Tahun",
            "Jumlah_Film": "Jumlah Film"
        }
    )

    st.plotly_chart(
        fig_year,
        use_container_width=True
    )


with col2:

    fig_year_rating = px.line(
        year_analysis,
        x="Year",
        y="Rata_Rating",
        markers=True,
        title="Tren Rata-rata Rating Berdasarkan Tahun",
        labels={
            "Year": "Tahun",
            "Rata_Rating": "Rata-rata Rating"
        }
    )

    st.plotly_chart(
        fig_year_rating,
        use_container_width=True
    )


st.divider()


# ==========================================
# 10. ANALISIS RATING DAN REVENUE
# ==========================================

st.header("💰 Analisis Rating dan Pendapatan")

st.markdown(
    "**Pertanyaan analisis:** "
    "Apakah film dengan rating tinggi selalu "
    "memiliki pendapatan yang tinggi?"
)

revenue_df = filtered_df[
    (filtered_df["Revenue (Millions)"] > 0) &
    (filtered_df["Votes"] > 0)
].copy()

if len(revenue_df) >= 2:

    correlation = revenue_df[
        ["Rating", "Revenue (Millions)", "Votes"]
    ].corr()

    col1, col2 = st.columns(2)

    with col1:

        fig_scatter = px.scatter(
            revenue_df,
            x="Rating",
            y="Revenue (Millions)",
            hover_name="Title",
            size="Votes",
            title="Hubungan Rating dan Revenue",
            labels={
                "Rating": "Rating IMDb",
                "Revenue (Millions)": "Revenue (Juta USD)",
                "Votes": "Jumlah Votes"
            },
            color="Rating",
            color_continuous_scale="Viridis"
        )

        st.plotly_chart(
            fig_scatter,
            use_container_width=True
        )

    with col2:

        fig_corr = px.imshow(
            correlation,
            text_auto=".2f",
            aspect="auto",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title="Matriks Korelasi Variabel"
        )

        st.plotly_chart(
            fig_corr,
            use_container_width=True
        )

    rating_revenue_corr = correlation.loc[
        "Rating", "Revenue (Millions)"
    ]

    st.info(
        f"💡 **Insight:** Korelasi antara Rating dan Revenue "
        f"adalah {rating_revenue_corr:.3f}. "
        "Nilai ini menunjukkan arah dan kekuatan hubungan "
        "linear, bukan hubungan sebab-akibat."
    )

else:

    st.warning(
        "Data Revenue yang tersedia belum cukup "
        "untuk menghitung korelasi."
    )


st.divider()


# ==========================================
# 11. FILM DENGAN RATING TERTINGGI
# ==========================================

st.header("🏆 Film dengan Rating Tertinggi")

top_rating = filtered_df.sort_values(
    "Rating", ascending=False
).head(10)

st.dataframe(
    top_rating[
        ["Title", "Genre", "Year", "Rating", "Votes"]
    ],
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 12. FILM DENGAN REVENUE TERTINGGI
# ==========================================

st.header("💎 Film dengan Pendapatan Tertinggi")

top_revenue = filtered_df.sort_values(
    "Revenue (Millions)", ascending=False
).head(10)

st.dataframe(
    top_revenue[
        [
            "Title", "Genre", "Year",
            "Rating", "Revenue (Millions)"
        ]
    ],
    use_container_width=True,
    hide_index=True
)


st.divider()


# ==========================================
# 13. DATASET FILM
# ==========================================

st.header("🗂️ Dataset Film IMDb")

st.markdown(
    "Berikut merupakan data film yang telah disesuaikan "
    "dengan filter dashboard."
)

st.dataframe(
    filtered_df.drop(columns=["Genre_List"]),
    use_container_width=True,
    hide_index=True
)

csv_data = filtered_df.drop(
    columns=["Genre_List"]
).to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Data CSV",
    data=csv_data,
    file_name="IMDb_Filtered_Data.csv",
    mime="text/csv"
)


# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.caption(
    "IMDb Movie Analytics Dashboard | "
    "Proyek UAS Pengolahan Data | "
    "Python, Pandas, Streamlit, dan Plotly"
)
