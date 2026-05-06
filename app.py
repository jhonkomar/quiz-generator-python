import streamlit as st
from pdf_reader import extract_text

if "page" not in st.session_state:
    st.session_state.page = 'upload'

if "soal" not in st.session_state:
    st.session_state.soal = None

if "jawaban" not in st.session_state:
    st.session_state.jawaban = {}

st.title("📖quizz maker by Jhon Komar📖")
st.caption("Generate quiz dari materi yang kamu upload")

if st.session_state.page == 'upload':
    file =  st.file_uploader("Upload materi PDF", 
                                   type="pdf",
                                   max_upload_size=5)
    
    jumlah_soal = st.number_input(
                                                 'Jumlah soal',
                                                 min_value=1,
                                                 max_value=50,
                                                value=10  )

    mode = st.selectbox(
                        "pilih tipe soal", [
                        'Semua PG', 'Semua BS', 'Mix 50/50'])
    
    if "tombol" not in st.session_state:
        st.session_state.tombol = False
    tombol = st.button("generate soal")
    if tombol == True:
        if file == None:
            st.write("tolong upload materi anda dalam bentuk file pdf")
        