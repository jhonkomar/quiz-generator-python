import streamlit as st
from pdf_reader import extract_text
from ai import generate_soal
st.set_page_config(layout="wide")

if "page" not in st.session_state:
    st.session_state.page = 'upload'

if "soal" not in st.session_state:
    st.session_state.soal = None

if "jawaban" not in st.session_state:
    st.session_state.jawaban = {}

if "soal_aktif" not in st.session_state:
    st.session_state.soal_aktif = 0  

st.title("📖quizzmake📖")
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

elif st.session_state.page == 'quiz':
    soal_sekarang = st.session_state.soal[st.session_state.soal_aktif]
    total_soal = len(st.session_state.soal)
    nomor = soal_sekarang['nomor']
    teks_soal = soal_sekarang['soal']
    pilihan = soal_sekarang.get('pilihan', None)
    st.write("**Navigasi Soal:**")
    cols = st.columns(15,gap='small')  
    for i, soal in enumerate(st.session_state.soal):
        col_index = i % 10  
        with cols[col_index]:
            if st.button(str(soal["nomor"]), key=f"nav_{i}"):
                st.session_state.soal_aktif = i
                st.rerun()
    kiri, kanan = st.columns([3, 1])
    with kiri:
        st.write(f"Soal {nomor} dari {total_soal}")
        st.write(teks_soal)
    
        if pilihan:
            opsi = [f"{key}. {val}" for key, val in pilihan.items()]
            jawaban_lama = st.session_state.jawaban.get(nomor, None)
            default_index = None
            if jawaban_lama:
        
                for i, op in enumerate(opsi):
                    if op[0] == jawaban_lama:
                        default_index = i
                        break
    
            jawaban_user = st.radio("Pilih jawaban:", opsi, key=f"soal_{nomor}",index=default_index)
    
            if jawaban_user:  
                st.session_state.jawaban[nomor] = jawaban_user[0]  
        else:
            jawaban_lama = st.session_state.jawaban.get(nomor,None)
            default_index = None
            if jawaban_lama == 'Benar':
                default_index = 0
            elif jawaban_lama == 'Salah':
                default_index = 1
            else:
                default_index = None
            jawaban_bs = st.radio("Pilih jawaban:", ["Benar", "Salah"], key=f"soal_{nomor}",index=default_index)
            
            if jawaban_bs:
                st.session_state.jawaban[nomor] = jawaban_bs

    with kanan:
        pr,nxt = st.columns(2)
        with pr:
            if st.button('<< PREV'):
                if st.session_state.soal_aktif > 0:
                    st.session_state.soal_aktif -= 1
                    st.rerun()

        with nxt:
            if st.button('NEXT >>'):
                if st.session_state.soal_aktif < total_soal - 1:
                    st.session_state.soal_aktif += 1
                    st.rerun()
    
        if st.session_state.soal_aktif == total_soal - 1:
             if st.button('PEMBAHASAN'):
                st.session_state.page = 'pembahasan'
                st.rerun()

elif st.session_state.page == 'pembahasan':
    st.header('Halaman Pembahasan🔎')