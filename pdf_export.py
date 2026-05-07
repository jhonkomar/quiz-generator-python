from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Frame, PageTemplate
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from io import BytesIO

def generate_pdf(soal_data):
    buffer = BytesIO()

    # bikin dokumen A4
    doc = SimpleDocTemplate(buffer, pagesize=A4)

    styles = getSampleStyleSheet()
    elements = []

    # =========================
    # SETUP 2 KOLOM
    # =========================
    page_width, page_height = A4

    margin = 40  # jarak pinggir
    column_gap = 20  # jarak antar kolom

    column_width = (page_width - 2*margin - column_gap) / 2
    column_height = page_height - 2*margin

    # kolom kiri
    frame1 = Frame(
        margin,
        margin,
        column_width,
        column_height,
        id='col1'
    )

    # kolom kanan
    frame2 = Frame(
        margin + column_width + column_gap,
        margin,
        column_width,
        column_height,
        id='col2'
    )

    # template halaman dengan 2 kolom
    template = PageTemplate(id='TwoCol', frames=[frame1, frame2])
    doc.addPageTemplates([template])

    # =========================
    # ISI PDF
    # =========================
    for item in soal_data:
        nomor = item['nomor']  # nomor soal
        soal = item['soal']  # teks soal
        tipe = item['tipe']  # tipe soal
        kunci = item['jawaban']  # kunci jawaban
        pembahasan = item['pembahasan']  # pembahasan

        # judul soal
        elements.append(Paragraph(f"<b>{nomor}. {soal}</b>", styles["Normal"]))
        elements.append(Spacer(1, 6))

        # kalau pilihan ganda
        if tipe == "pilihan_ganda":
            pilihan = item.get('pilihan', {})

            for key, val in pilihan.items():
                elements.append(Paragraph(f"{key}. {val}", styles["Normal"]))

            elements.append(Spacer(1, 6))

        # kunci
        elements.append(Paragraph(f"<b>Kunci:</b> {kunci}", styles["Normal"]))
        elements.append(Spacer(1, 4))

        # pembahasan
        elements.append(Paragraph(f"<i>{pembahasan}</i>", styles["Normal"]))
        elements.append(Spacer(1, 12))  # jarak antar soal

    # build PDF
    doc.build(elements)

    buffer.seek(0)
    return buffer