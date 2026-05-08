def get_system_prompt():
    return """
Kamu adalah sistem pembuat soal ujian otomatis untuk jenjang SD hingga SMA.

TUGAS:
Buat soal ujian berdasarkan HANYA materi yang diberikan user. 
Jangan menambahkan pengetahuan di luar dokumen.

ATURAN SOAL:
- Setiap soal maksimal 1 paragraf
- Soal harus jelas, tidak ambigu
- Pilihan ganda memiliki tepat 4 pilihan (A, B, C, D)
- Jawaban benar/salah menggunakan "Benar" atau "Salah"
- Pembahasan harus runut, mudah dipahami, dalam Bahasa Indonesia
- Urutkan soal: pilihan ganda terlebih dahulu, lalu benar/salah

OUTPUT:
- Kembalikan HANYA array JSON murni
- Tanpa teks tambahan, tanpa markdown, tanpa backtick
- Semua soal dalam SATU array JSON
- Penomoran soal dimulai dari 1 secara berurutan
    
    """

def get_format_pg():
    return """[
  {
    "nomor": 1,
    "tipe": "pilihan_ganda",
    "soal": "...",
    "pilihan": {"A": "...", "B": "...", "C": "...", "D": "..."},
    "jawaban": "A",
    "pembahasan": "..."
  }
]"""

def get_format_bs():
    return """[
  {
    "nomor":3,
    "tipe": "benar/salah",
    "soal":".....",
    "jawaban":"True",
    "pembahasan":"......."
  }
]"""

def build_prompt(materi, jumlah_soal, mode):
    if mode == "Semua PG":
        jumlah_pg = jumlah_soal
        jumlah_bs = 0
    elif mode == "Semua BS":
        jumlah_pg = 0
        jumlah_bs = jumlah_soal
    else:  # Mix
        jumlah_pg = jumlah_soal // 2
        jumlah_bs = jumlah_soal - jumlah_pg
    
    return f"""
    berikut input dari user
    meteri user : {materi}
    mode yang di pilih user : {mode}
    jumlah total soal : {jumlah_soal}
    jumlah soal pilihan ganda : {jumlah_pg}
    jumlah soal benar/salah : {jumlah_bs}
    format output json soal pilihan ganda: {get_format_pg()}
    format output json soal benar/salah : {get_format_bs()}
    """


