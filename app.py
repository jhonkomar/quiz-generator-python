import streamlit as st
from pdf_reader import extract_text
from ai import generate_soal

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
    
    tombol = st.button('generate soal')
    if tombol == True:
        if file is None:
            st.error('materi tidak boleh kosong')
        else:
            with st.status("Generating soal..."):
                 st.write("Membaca PDF...")        
                 teks = extract_text(file)         
    
                 st.write("Menghubungi AI...")     
                 st.session_state.soal = generate_soal(teks, jumlah_soal, mode)  

            st.session_state.page = "quiz"
            st.rerun()