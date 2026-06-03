import streamlit as st
import pandas as pd

# ==========================
# KONFIGURASI HALAMAN
# ==========================
st.set_page_config(
    page_title="Identifikasi Aldehid dan Keton",
    page_icon="🧪",
    layout="wide"
)

# ==========================
# CSS SEDERHANA
# ==========================
st.markdown("""
<style>
.main{
    background-color:#f8f9fa;
}
h1,h2,h3{
    color:#0d6efd;
}
</style>
""", unsafe_allow_html=True)

# ==========================
# SIDEBAR
# ==========================
menu = st.sidebar.radio(
    "📌 Pilih Menu",
    [
        "🏠 Beranda",
        "📚 Teori Dasar",
        "⚗️ Sifat Aldehid & Keton",
        "🧪 Uji Identifikasi",
        "🧬 Hemiasetal & Asetal",
        "🔬 Praktikum Virtual",
        "📊 Tabel Hasil",
        "📝 Kuis",
        "🎯 Kesimpulan"
    ]
)

# =====================================================
# BERANDA
# =====================================================
if menu == "🏠 Beranda":

    st.title("🧪 Identifikasi Aldehid dan Keton")

    st.markdown("""
### Selamat Datang

Web ini dibuat untuk membantu mempelajari identifikasi aldehid dan keton secara interaktif.

### Materi yang Dipelajari
✅ Teori Dasar Aldehid dan Keton

✅ Sifat Fisika dan Kimia

✅ Uji Schiff

✅ Uji Tollens

✅ Uji Fehling

✅ Uji Natrium Bisulfit

✅ Pembentukan Hemiasetal dan Asetal

✅ Praktikum Virtual

✅ Kuis Interaktif

### Tujuan Pembelajaran
1. Memahami perbedaan aldehid dan keton.
2. Menjelaskan prinsip uji identifikasi aldehid dan keton.
3. Menentukan hasil positif dan negatif suatu pengujian.
4. Memahami pembentukan hemiasetal dan asetal.
""")

# =====================================================
# TEORI DASAR
# =====================================================
elif menu == "📚 Teori Dasar":

    st.header("📚 Teori Dasar")

    tab1, tab2, tab3 = st.tabs(
        ["Aldehid", "Keton", "Perbedaan"]
    )

    with tab1:
        st.subheader("Aldehid")

        st.latex(r"R-CHO")

        st.write("""
Aldehid adalah senyawa organik yang memiliki gugus karbonil (C=O)
di ujung rantai karbon.

Contoh:
- Formaldehid (HCHO)
- Benzaldehid (C₆H₅CHO)

Aldehid mudah mengalami oksidasi menjadi asam karboksilat.
""")

    with tab2:

        st.subheader("Keton")

        st.latex(r"R-CO-R")

        st.write("""
Keton adalah senyawa organik yang memiliki gugus karbonil
di tengah rantai karbon.

Contoh:
- Aseton
- Metil etil keton

Keton lebih sulit teroksidasi dibanding aldehid.
""")

    with tab3:

        st.subheader("Perbedaan Aldehid dan Keton")

        data = pd.DataFrame({
            "Aldehid":[
                "Karbonil di ujung rantai",
                "Mudah teroksidasi",
                "Positif Tollens",
                "Positif Fehling"
            ],
            "Keton":[
                "Karbonil di tengah rantai",
                "Sulit teroksidasi",
                "Negatif Tollens",
                "Negatif Fehling"
            ]
        })

        st.table(data)

# =====================================================
# SIFAT
# =====================================================
elif menu == "⚗️ Sifat Aldehid & Keton":

    st.header("⚗️ Sifat Aldehid dan Keton")

    st.subheader("Sifat Fisika")

    st.markdown("""
- Memiliki gugus karbonil yang bersifat polar.
- Titik didih lebih tinggi dibanding alkana dengan massa molekul sama.
- Senyawa rantai pendek larut dalam air.
- Memiliki bau khas.
""")

    st.subheader("Sifat Kimia")

    st.markdown("""
### 1. Oksidasi
Aldehid mudah teroksidasi menjadi asam karboksilat.

### 2. Reduksi
Aldehid dan keton dapat direduksi menjadi alkohol.

### 3. Reaksi Adisi Nukleofilik
Gugus karbonil dapat bereaksi dengan berbagai nukleofil seperti alkohol dan bisulfit.
""")

# =====================================================
# UJI IDENTIFIKASI
# =====================================================
elif menu == "🧪 Uji Identifikasi":

    st.header("🧪 Uji Identifikasi")

    uji = st.selectbox(
        "Pilih Pereaksi",
        ["Schiff", "Tollens", "Fehling", "NaHSO₃"]
    )

    if uji == "Schiff":

        st.subheader("Uji Schiff")

        st.write("""
Prinsip:
Aldehid mengembalikan warna pereaksi Schiff yang semula tidak berwarna menjadi merah muda hingga ungu.

Hasil Positif:
Warna merah muda atau ungu.

Hasil Negatif:
Tidak terjadi perubahan warna.
""")

    elif uji == "Tollens":

        st.subheader("Uji Tollens")

        st.write("""
Prinsip:
Aldehid mereduksi ion Ag⁺ menjadi logam Ag.

Hasil Positif:
Terbentuk cermin perak.

Hasil Negatif:
Tidak terbentuk cermin perak.
""")

        st.latex(
            r"RCHO + 2Ag^+ \rightarrow RCOOH + 2Ag"
        )

    elif uji == "Fehling":

        st.subheader("Uji Fehling")

        st.write("""
Prinsip:
Aldehid mereduksi ion Cu²⁺ menjadi Cu₂O.

Hasil Positif:
Endapan merah bata.

Hasil Negatif:
Larutan tetap biru.
""")

        st.latex(
            r"RCHO + Cu^{2+} \rightarrow Cu_2O"
        )

    elif uji == "NaHSO₃":

        st.subheader("Uji Natrium Bisulfit")

        st.write("""
Prinsip:
Aldehid dan beberapa keton bereaksi membentuk senyawa adisi bisulfit.

Hasil Positif:
Terbentuk kristal atau endapan adisi.

Hasil Negatif:
Tidak terbentuk adisi.
""")

# =====================================================
# HEMIASETAL DAN ASETAL
# =====================================================
elif menu == "🧬 Hemiasetal & Asetal":

    st.header("🧬 Pembentukan Hemiasetal dan Asetal")

    reaksi = st.selectbox(
        "Pilih Reaksi",
        [
            "Formaldehida + Etanol + HCl",
            "Formaldehida + Etanol + Air",
            "Formaldehida + Air",
            "Aseton + Alkohol"
        ]
    )

    if reaksi == "Formaldehida + Etanol + HCl":

        st.success("Membentuk Asetal")

        st.write("""
Dalam suasana asam, aldehid bereaksi dengan dua molekul alkohol menghasilkan asetal.
""")

    elif reaksi == "Formaldehida + Etanol + Air":

        st.info("Membentuk Hemiasetal")

        st.write("""
Aldehid bereaksi dengan satu molekul alkohol membentuk hemiasetal.
""")

    elif reaksi == "Formaldehida + Air":

        st.info("Membentuk Gem-Diol")

        st.write("""
Formaldehida mudah terhidrasi membentuk gem-diol.
""")

    elif reaksi == "Aseton + Alkohol":

        st.info("Membentuk Hemiketal/Ketal")

        st.write("""
Keton bereaksi dengan alkohol membentuk hemiketal dan selanjutnya ketal.
""")

# =====================================================
# PRAKTIKUM VIRTUAL
# =====================================================
elif menu == "🔬 Praktikum Virtual":

    st.header("🔬 Praktikum Virtual")

    sampel = st.selectbox(
        "Pilih Sampel",
        ["Formaldehid", "Benzaldehid", "Aseton"]
    )

    pereaksi = st.selectbox(
        "Pilih Pereaksi",
        ["Schiff", "Tollens", "Fehling", "NaHSO₃"]
    )

    if st.button("Lihat Hasil"):

        data = {

            ("Formaldehid","Schiff"):
            ["POSITIF",
             "Formaldehid adalah aldehid sehingga memberikan warna ungu.",
             "R-CHO + Schiff → warna ungu"],

            ("Formaldehid","Tollens"):
            ["POSITIF",
             "Aldehid mereduksi ion Ag⁺ menjadi Ag.",
             "HCHO + Ag⁺ → HCOOH + Ag"],

            ("Formaldehid","Fehling"):
            ["POSITIF",
             "Mereduksi Cu²⁺ menjadi Cu₂O merah bata.",
             "HCHO + Cu²⁺ → Cu₂O"],

            ("Formaldehid","NaHSO₃"):
            ["POSITIF",
             "Membentuk senyawa adisi bisulfit.",
             "HCHO + NaHSO₃ → adisi"],

            ("Benzaldehid","Schiff"):
            ["POSITIF",
             "Termasuk aldehid.",
             "Benzaldehid + Schiff → warna ungu"],

            ("Benzaldehid","Tollens"):
            ["POSITIF",
             "Mereduksi ion perak.",
             "Benzaldehid + Ag⁺ → Ag"],

            ("Benzaldehid","Fehling"):
            ["NEGATIF",
             "Aldehid aromatik tidak mereduksi Fehling.",
             "Tidak terbentuk Cu₂O"],

            ("Benzaldehid","NaHSO₃"):
            ["POSITIF",
             "Membentuk senyawa adisi.",
             "Benzaldehid + NaHSO₃ → adisi"],

            ("Aseton","Schiff"):
            ["NEGATIF",
             "Aseton adalah keton.",
             "Tidak terjadi reaksi"],

            ("Aseton","Tollens"):
            ["NEGATIF",
             "Keton tidak mereduksi Ag⁺.",
             "Tidak terbentuk cermin perak"],

            ("Aseton","Fehling"):
            ["NEGATIF",
             "Keton tidak mereduksi Cu²⁺.",
             "Tidak terbentuk Cu₂O"],

            ("Aseton","NaHSO₃"):
            ["POSITIF",
             "Aseton membentuk senyawa adisi bisulfit.",
             "CH₃COCH₃ + NaHSO₃ → adisi"]
        }

        hasil = data[(sampel,pereaksi)]

        st.subheader("Hasil Pengamatan")

        if hasil[0] == "POSITIF":
            st.success("POSITIF")
        else:
            st.error("NEGATIF")

        st.write("### Alasan")
        st.write(hasil[1])

        st.write("### Reaksi")
        st.code(hasil[2])

# =====================================================
# TABEL HASIL
# =====================================================
elif menu == "📊 Tabel Hasil":

    st.header("📊 Tabel Hasil Pengamatan")

    tabel = pd.DataFrame({
        "Sampel":["Formaldehid","Benzaldehid","Aseton"],
        "Schiff":["Positif","Positif","Negatif"],
        "Tollens":["Positif","Positif","Negatif"],
        "Fehling":["Positif","Negatif","Negatif"],
        "NaHSO₃":["Positif","Positif","Positif"]
    })

    st.dataframe(tabel, use_container_width=True)

# =====================================================
# KUIS
# =====================================================
elif menu == "📝 Kuis":

    st.header("📝 Kuis Interaktif")

    score = 0

    q1 = st.radio(
        "1. Pereaksi yang menghasilkan cermin perak adalah:",
        ["Schiff","Tollens","Fehling","NaHSO₃"],
        key="q1"
    )

    q2 = st.radio(
        "2. Senyawa yang termasuk keton adalah:",
        ["Formaldehid","Benzaldehid","Aseton","Glukosa"],
        key="q2"
    )

    q3 = st.radio(
        "3. Hasil positif Fehling adalah:",
        ["Cermin perak","Endapan merah bata","Warna ungu","Tidak berubah"],
        key="q3"
    )

    q4 = st.radio(
        "4. Aldehid mudah mengalami:",
        ["Reduksi","Oksidasi","Sublimasi","Polimerisasi"],
        key="q4"
    )

    q5 = st.radio(
        "5. Aseton memberikan hasil negatif pada:",
        ["Schiff","Tollens","Fehling","Semua benar"],
        key="q5"
    )

    if st.button("Periksa Nilai"):

        if q1 == "Tollens":
            score += 20

        if q2 == "Aseton":
            score += 20

        if q3 == "Endapan merah bata":
            score += 20

        if q4 == "Oksidasi":
            score += 20

        if q5 == "Semua benar":
            score += 20

        st.success(f"Nilai Anda = {score}")

        st.write("### Kunci Jawaban")
        st.write("""
1. Tollens

2. Aseton

3. Endapan merah bata

4. Oksidasi

5. Semua benar
""")

# =====================================================
# KESIMPULAN
# =====================================================
elif menu == "🎯 Kesimpulan":

    st.header("🎯 Kesimpulan")

    st.markdown("""
### Kesimpulan

1. Aldehid dan keton merupakan senyawa yang mengandung gugus karbonil (C=O).

2. Aldehid lebih mudah teroksidasi dibandingkan keton.

3. Pereaksi Schiff, Tollens, dan Fehling digunakan untuk mengidentifikasi aldehid.

4. Formaldehid memberikan hasil positif pada Schiff, Tollens, Fehling, dan NaHSO₃.

5. Benzaldehid positif pada Schiff, Tollens, dan NaHSO₃ tetapi negatif pada Fehling.

6. Aseton negatif pada Schiff, Tollens, dan Fehling namun positif pada NaHSO₃.

7. Reaksi aldehid dan keton dengan alkohol dapat menghasilkan hemiasetal, asetal, hemiketal, atau ketal.
""")
