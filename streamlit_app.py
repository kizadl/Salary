# Import Libraries
import streamlit as st
import pandas as pd
import pickle
from sklearn.linear_model import LinearRegression

# Load Model
try:
    with open('salary_prediction_model.pkl', 'rb') as file:
        model = pickle.load(file)
except FileNotFoundError:
    st.error("File model 'salary_prediction_model.pkl' tidak ditemukan.")
    st.info("Harap jalankan skrip training terlebih dahulu untuk membuat file model.")
    st.stop()

# Judul Aplikasi
st.markdown(
    """
    <h1 style='text-align: center; color: white;'>Prediksi Gaji Berdasarkan Pengalaman Kerja</h1>
    <h3 style='text-align: center; color: gray;'>Menggunakan Model Linear Regression</h3>
    <br>
    """,
    unsafe_allow_html=True
)

# Input jumlah tahun pengalaman kerja
experience = st.text_area("Masukkan jumlah tahun pengalaman kerja Anda di sini:")

# Inisialisasi session state untuk menyimpan riwayat prediksi
if "history" not in st.session_state:
    st.session_state.history = []

# Prediksi gaji berdasarkan input
if st.button("Prediksi Gaji"):
    try:
        exp_value = float(experience)  # konversi ke float
        prediction = model.predict([[exp_value]])[0]
        st.success(f"Prediksi Gaji untuk {exp_value} tahun pengalaman: ${prediction:,.2f}")

        # simpan ke history
        st.session_state.history.append({
            "YearsExperience": exp_value,
            "PredictedSalary": prediction
        })

    except ValueError:
        st.error("Harap masukkan angka yang valid!")

# Tampilan Riwayat Prediksi
if st.session_state.history:
    st.markdown("Riwayat Prediksi")
    history_df = pd.DataFrame(st.session_state.history)

    # Rename kolom
    history_df.rename(columns={
        "YearsExperience": "Pengalaman (Tahun)",
        "PredictedSalary": "Prediksi Gaji"
    }, inplace=True)

    # Penomoran indeks
    history_df.index = history_df.index + 1 
    
    # Tabel Riwayat
    st.dataframe(
        history_df.style.format({
            "Pengalaman (Tahun)": "{:.1f}",
            "Prediksi Gaji": "${:,.2f}"
        }),
        use_container_width=True
    )

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>Dibuat oleh <b>deopavenda</b> • Aplikasi Streamlit</p>",
    unsafe_allow_html=True
)
