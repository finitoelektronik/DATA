"""Buat Katalog_Antena_Finito.pdf dan Data_Antena_Finito.pdf dari data/antena/antena.csv
+ skema harga data/harga/Harga_Mitra_CAP.pptx (angka potongan disalin dari pptx).
Pemakaian (dari root repo):  python3 dokumen/antena/sumber/buat_katalog.py
"""
import csv
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Table, TableStyle, SimpleDocTemplate, Spacer, Image as RLImage
from reportlab.lib.styles import ParagraphStyle

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / 'data/antena'; OUT = ROOT / 'dokumen/antena'
F = '/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('R', F + 'DejaVuSans.ttf')); pdfmetrics.registerFont(TTFont('B', F + 'DejaVuSans-Bold.ttf'))
NAVY = colors.HexColor('#0B2E6B'); BLUE = colors.HexColor('#1F5FD1'); ORANGE = colors.HexColor('#F28C1E')
LIGHT = colors.HexColor('#EEF3FB'); GREY = colors.HexColor('#5A6270'); LINE = colors.HexColor('#D5DCE8')

rows = list(csv.DictReader(open(DATA / 'antena.csv', encoding='utf-8-sig')))
ant = [r for r in rows if not r['kategori'].startswith('Produk lain')]
ORDER = ['Yagi outdoor', 'Outdoor "UFO" (dipasang di tiang)', 'Outdoor dengan rotor', 'Panel dua pita (VHF+UHF)',
         'Panel aktif gain tinggi', 'Panel pasif', 'Antena tipis (flat)', 'Antena mini (batang)']
ant.sort(key=lambda r: (ORDER.index(r['kategori']), int(r['baris_excel'])))

def fmt_freq(s): return s.replace('Mhz', '').replace('/', ' / ') + ' MHz'
def fmt_gain(s): return s.replace('dBi', ' dBi').replace('/', ' / ')
def fmt_box(s): return (s.replace('*', ' × ') + ('' if s.endswith('cm') or s in ('', '/') else ' cm')) if s and s != '/' else '—'
def nz(s): return s if s not in ('', '/') else '—'
def fotoreader(rel): return ImageReader(str(DATA / rel))

# ===================== KATALOG =====================
W, H = A4
c = canvas.Canvas(str(OUT / 'Katalog_Antena_Finito.pdf'), pagesize=A4)
c.setTitle('Katalog Antena TV FINITO & ELSTON 2026'); c.setAuthor('FINITO')
page = [0]
def para(txt, x, y, w, size=9.5, font='R', color=colors.black):
    p = Paragraph(txt, ParagraphStyle('p', fontName=font, fontSize=size, leading=size * 1.35, textColor=color))
    _, h = p.wrap(w, 1000); p.drawOn(c, x, y - h); return h
def header(title, num):
    c.setFillColor(NAVY); c.rect(0, H - 26 * mm, W, 26 * mm, fill=1, stroke=0)
    c.setFillColor(ORANGE); c.rect(0, H - 27.5 * mm, W, 1.5 * mm, fill=1, stroke=0)
    c.setFillColor(ORANGE); c.setFont('B', 10); c.drawString(18 * mm, H - 12 * mm, num)
    c.setFillColor(colors.white); c.setFont('B', 18); c.drawString(18 * mm, H - 20 * mm, title)
    c.setFont('B', 11); c.drawRightString(W - 18 * mm, H - 16 * mm, 'FINITO · ELSTON')
def footer():
    page[0] += 1
    c.setStrokeColor(LINE); c.line(18 * mm, 14 * mm, W - 18 * mm, 14 * mm)
    c.setFont('R', 7.5); c.setFillColor(GREY)
    c.drawString(18 * mm, 9.5 * mm, 'Katalog Antena TV 2026 · Sumber data: TV ANTENNA TABLE 2026 (pabrik) & Harga Mitra CAP')
    c.drawRightString(W - 18 * mm, 9.5 * mm, str(page[0]))
def draw_img(rel, x, y, w, h):
    ir = fotoreader(rel); iw, ih = ir.getSize(); s = min(w / iw, h / ih)
    c.drawImage(ir, x + (w - iw * s) / 2, y + (h - ih * s) / 2, iw * s, ih * s, mask='auto')

# --- Sampul
c.setFillColor(NAVY); c.rect(0, 0, W, H, fill=1, stroke=0)
c.setFillColor(colors.white); c.roundRect(W * 0.42, H * 0.30, W * 0.62, H * 0.50, 10 * mm, fill=1, stroke=0)
hero = ['FAD-N880', 'FAD-600', 'FAD-750-2', 'Finito F16C']
pos = [(0.46, 0.56, 0.50, 0.22), (0.47, 0.32, 0.20, 0.22), (0.68, 0.34, 0.30, 0.20), (0.82, 0.56, 0.15, 0.20)]
byname = {r['model']: r for r in ant}
for m, (x, y, w, h) in zip(hero, pos): draw_img(byname[m]['foto'], W * x, H * y, W * w, H * h)
c.setFillColor(ORANGE); c.rect(18 * mm, H - 40 * mm, 14 * mm, 2 * mm, fill=1, stroke=0)
c.setFillColor(colors.white); c.setFont('B', 14); c.drawString(18 * mm, H - 34 * mm, 'FINITO · ELSTON')
c.setFont('B', 38); c.drawString(18 * mm, H * 0.22, 'Katalog Antena TV')
c.setFillColor(ORANGE); c.setFont('B', 18); c.drawString(18 * mm, H * 0.22 - 12 * mm, 'Edisi 2026')
c.setFillColor(colors.HexColor('#D6E0F2')); c.setFont('R', 10.5)
c.drawString(18 * mm, H * 0.22 - 24 * mm, f'{len(ant)} model antena · Spesifikasi & data kemasan dari pabrik · Skema Harga Mitra CAP')
c.showPage()

# --- Daftar produk (grid per kategori)
header('Daftar Produk', '01'); y = H - 36 * mm
NC = 6; cw = (W - 36 * mm - (NC - 1) * 4 * mm) / NC; ch = 42 * mm; detail_page = {}
per_page = 3
def hitung_halaman_daftar():
    n, yy = 1, H - 36 * mm
    for kat in ORDER:
        k = len([r for r in ant if r['kategori'] == kat]); need = 7 * mm + ((k + NC - 1) // NC) * (ch + 4 * mm)
        if yy - need < 20 * mm: n += 1; yy = H - 36 * mm
        yy -= 8 * mm + ((k + NC - 1) // NC - 1) * (ch + 4 * mm) + ch + 6 * mm
    return n
first_detail = hitung_halaman_daftar() + 1
for i, r in enumerate(ant): detail_page[r['model']] = first_detail + i // per_page
def grid_start(): return H - 36 * mm
for kat in ORDER:
    items = [r for r in ant if r['kategori'] == kat]
    need = 7 * mm + ((len(items) + NC - 1) // NC) * (ch + 4 * mm)
    if y - need < 20 * mm:
        footer(); c.showPage(); header('Daftar Produk', '01'); y = grid_start()
    c.setFillColor(NAVY); c.setFont('B', 10.5); c.drawString(18 * mm, y - 4 * mm, kat)
    c.setFillColor(GREY); c.setFont('R', 8); c.drawRightString(W - 18 * mm, y - 4 * mm, f'{len(items)} model')
    y -= 8 * mm
    for i, r in enumerate(items):
        if i and i % NC == 0: y -= ch + 4 * mm
        x = 18 * mm + (i % NC) * (cw + 4 * mm)
        c.setFillColor(LIGHT); c.roundRect(x, y - ch, cw, ch, 3 * mm, fill=1, stroke=0)
        c.setFillColor(colors.white); c.roundRect(x + 2 * mm, y - 27 * mm, cw - 4 * mm, 25 * mm, 2 * mm, fill=1, stroke=0)
        draw_img(r['foto'], x + 3 * mm, y - 26 * mm, cw - 6 * mm, 23 * mm)
        c.setFillColor(ORANGE); c.setFont('B', 6.5); c.drawString(x + 2.5 * mm, y - 31 * mm, r['merek'])
        c.setFillColor(NAVY); c.setFont('B', 8.3); fs = 8.3
        while pdfmetrics.stringWidth(r['model'], 'B', fs) > cw - 5 * mm: fs -= 0.2
        c.setFont('B', fs); c.drawString(x + 2.5 * mm, y - 35 * mm, r['model'])
        c.setFillColor(GREY); c.setFont('R', 7); c.drawString(x + 2.5 * mm, y - 39 * mm, fmt_gain(r['gain']))
        c.setFillColor(BLUE); c.setFont('B', 6.5); c.drawRightString(x + cw - 2.5 * mm, y - 42 * mm, f'hal. {detail_page[r["model"]]}')
    y -= ch + 6 * mm
footer(); c.showPage()
assert page[0] + 1 == first_detail, f'daftar produk {page[0]} halaman, sesuaikan first_detail'

# --- Detail produk
def spec_rows(x, y, w, rows_, label, lw):
    c.setFillColor(NAVY); c.setFont('B', 7.5); c.drawString(x, y, label); y -= 1.5 * mm
    for k, v in rows_:
        c.setStrokeColor(LINE); c.line(x, y - 4.6 * mm, x + w, y - 4.6 * mm)
        c.setFillColor(GREY); c.setFont('R', 7.8); c.drawString(x, y - 3.4 * mm, k)
        c.setFillColor(colors.black); c.setFont('B', 7.8); c.drawString(x + lw, y - 3.4 * mm, v)
        y -= 5 * mm
    return y
for start in range(0, len(ant), per_page):
    header('Detail Produk', '02'); top = H - 33 * mm; bh = 78 * mm
    for j, r in enumerate(ant[start:start + per_page]):
        t = top - j * (bh + 4 * mm)
        c.setFillColor(LIGHT); c.roundRect(18 * mm, t - bh, 62 * mm, bh, 4 * mm, fill=1, stroke=0)
        c.setFillColor(colors.white); c.roundRect(21 * mm, t - 56 * mm, 56 * mm, 53 * mm, 3 * mm, fill=1, stroke=0)
        draw_img(r['foto'], 23 * mm, t - 54 * mm, 52 * mm, 49 * mm)
        aks = [a for a in r['foto_aksesori'].split(';') if a]
        if aks:
            c.setFillColor(GREY); c.setFont('R', 6.5); c.drawString(21 * mm, t - 60 * mm, 'Aksesori dalam paket (foto pabrik):')
            for k, a in enumerate(aks):
                c.setFillColor(colors.white); c.roundRect(21 * mm + k * 19 * mm, t - 76 * mm, 17 * mm, 14 * mm, 1.5 * mm, fill=1, stroke=0)
                draw_img(a, 22 * mm + k * 19 * mm, t - 75 * mm, 15 * mm, 12 * mm)
        x = 86 * mm; w = W - 18 * mm - x
        c.setFillColor(ORANGE); c.setFont('B', 7.5); c.drawString(x, t - 4 * mm, f"{r['merek']}  ·  {r['kategori'].upper()}")
        c.setFillColor(NAVY); c.setFont('B', 17); c.drawString(x, t - 11.5 * mm, r['model'])
        lw_, rw_ = 54 * mm, w - 58 * mm
        spec_rows(x, t - 18 * mm, lw_, [('Gain', fmt_gain(r['gain'])), ('Frekuensi', fmt_freq(r['frekuensi'])),
                                          ('Impedansi', r['impedansi']), ('VSWR', r['vswr'])], 'SPESIFIKASI', 16 * mm)
        cb = r['cbm_karton']
        spec_rows(x + lw_ + 4 * mm, t - 18 * mm, rw_,
                  [('Color box', fmt_box(r['ukuran_color_box'])), ('Isi / karton', (r['pcs_per_karton'] + ' set') if nz(r['pcs_per_karton']) != '—' else '—'),
                   ('Karton', fmt_box(r['ukuran_karton'])), ('Volume', f'{float(cb):.3f} m³' if cb else '—'),
                   ('N.W / G.W', f"{r['nw_per_karton_kg']} / {r['gw_per_karton_kg']} kg" if r['nw_per_karton_kg'] else '—')], 'KEMASAN', 20 * mm)
        if r['catatan']:
            para('<i>' + r['catatan'] + '</i>', x, t - 50 * mm, w, 7, color=GREY)
        c.setFillColor(NAVY); c.roundRect(x, t - bh, w, 8 * mm, 2 * mm, fill=1, stroke=0)
        c.setFillColor(colors.white); c.setFont('B', 8.5); c.drawString(x + 4 * mm, t - bh + 2.8 * mm, 'Harga MD')
        c.setFillColor(ORANGE); c.drawRightString(x + w - 4 * mm, t - bh + 2.8 * mm, 'Hubungi sales FINITO')
    footer(); c.showPage()

# --- Cara beli (dari Harga_Mitra_CAP.pptx)
header('Cara Beli Lebih Hemat', '03')
para('<b>Harga Anda = Harga MD dikurangi potongan sesuai cara bayar.</b> Harga sama untuk semua toko.', 18 * mm, H - 36 * mm, W - 36 * mm, 10, color=GREY)
def tiles(items, y, label):
    c.setFillColor(NAVY); c.setFont('B', 10); c.drawString(18 * mm, y + 30 * mm, label)
    n = len(items); tw = (W - 36 * mm - (n - 1) * 5 * mm) / n
    for i, (big, small, hi) in enumerate(items):
        x = 18 * mm + i * (tw + 5 * mm)
        c.setFillColor(ORANGE if hi else LIGHT); c.roundRect(x, y, tw, 25 * mm, 3 * mm, fill=1, stroke=0)
        c.setFillColor(colors.white if hi else NAVY); c.setFont('B', 18); c.drawCentredString(x + tw / 2, y + 12 * mm, big)
        c.setFillColor(colors.white if hi else GREY); c.setFont('R', 8); c.drawCentredString(x + tw / 2, y + 5 * mm, small)
tiles([('0%', 'Tempo 90 hari', 0), ('-1%', 'Tempo 60 hari', 0), ('-2%', 'Tempo 30 hari', 0), ('-3%', 'Tunai saat tiba', 0)], H - 83 * mm, 'Potongan Tempo & Tunai')
tiles([('-4%', 'Saldo Rp 50 jt', 0), ('-5%', 'Saldo Rp 100 jt', 0), ('-6%', 'Saldo Rp 150 jt', 0), ('-7%', 'Saldo Rp 200 jt', 1)], H - 128 * mm, 'Potongan Deposit (Saldo Minimal)')
para('<b>Penting:</b> potongan deposit dihitung dari <b>sisa saldo</b> saat order dikonfirmasi, bukan dari setoran awal. '
     'Contoh: setor Rp 200 jt (-7%) → saldo tersisa Rp 120 jt (-5%) → isi ulang ke Rp 160 jt (-6%).', 18 * mm, H - 135 * mm, W - 36 * mm, 9)
y = H - 158 * mm; c.setFillColor(NAVY); c.setFont('B', 10); c.drawString(18 * mm, y, 'Simulasi untuk Harga MD Rp 1.000.000'); y -= 4 * mm
sim = [('Cara bayar', 'Potongan', 'Harga Anda', 'Hemat'), ('Tempo 90 hari', '—', 'Rp 1.000.000', '—'), ('Tempo 60 hari', '-1%', 'Rp 990.000', 'Rp 10.000'),
       ('Tempo 30 hari', '-2%', 'Rp 980.000', 'Rp 20.000'), ('Tunai saat barang tiba', '-3%', 'Rp 970.000', 'Rp 30.000'), ('Deposit Rp 50 juta', '-4%', 'Rp 960.000', 'Rp 40.000'),
       ('Deposit Rp 100 juta', '-5%', 'Rp 950.000', 'Rp 50.000'), ('Deposit Rp 150 juta', '-6%', 'Rp 940.000', 'Rp 60.000'), ('Deposit Rp 200 juta', '-7%', 'Rp 930.000', 'Rp 70.000')]
cols = [18 * mm, 85 * mm, 120 * mm, 160 * mm]
for i, rr in enumerate(sim):
    rh = 6.5 * mm
    c.setFillColor(NAVY if i == 0 else (LIGHT if i % 2 else colors.white)); c.rect(18 * mm, y - rh, W - 36 * mm, rh, fill=1, stroke=0)
    c.setFillColor(colors.white if i == 0 else colors.black); c.setFont('B' if i in (0, 8) else 'R', 8.5)
    for cx, tt in zip(cols, rr): c.drawString(cx + 3 * mm, y - 4.4 * mm, tt)
    y -= rh
footer(); c.showPage()

# --- Bonus & ketentuan
header('Bonus & Ketentuan', '04')
c.setFillColor(NAVY); c.setFont('B', 11); c.drawString(18 * mm, H - 40 * mm, 'Bonus Akhir Tahun')
para('Bonus barang gratis dari total pembelian setahun, sama untuk pelanggan lama dan baru.', 18 * mm, H - 43 * mm, W - 36 * mm, 9.5, color=GREY)
tw = (W - 36 * mm - 10 * mm) / 3
for i, lv in enumerate(['Rp 1 miliar', 'Rp 3 miliar', 'Rp 5 miliar']):
    x = 18 * mm + i * (tw + 5 * mm); yy = H - 90 * mm
    c.setFillColor(LIGHT); c.roundRect(x, yy, tw, 36 * mm, 3 * mm, fill=1, stroke=0)
    c.setFillColor(GREY); c.setFont('R', 8.5); c.drawCentredString(x + tw / 2, yy + 28 * mm, 'Pembelian di atas')
    c.setFillColor(NAVY); c.setFont('B', 15); c.drawCentredString(x + tw / 2, yy + 20 * mm, lv)
    c.setFillColor(ORANGE); c.setFont('B', 13); c.drawCentredString(x + tw / 2, yy + 10 * mm, '___ %')
    c.setFillColor(GREY); c.setFont('R', 8); c.drawCentredString(x + tw / 2, yy + 5 * mm, 'bonus barang')
para('Persentase bonus akan diumumkan oleh FINITO.', 18 * mm, H - 93 * mm, W - 36 * mm, 8, color=GREY)
c.setFillColor(NAVY); c.setFont('B', 11); c.drawString(18 * mm, H - 110 * mm, 'Ketentuan')
yy = H - 116 * mm
for t, d in [('Harga sama untuk semua toko', 'Tidak ada harga khusus untuk toko mana pun.'),
             ('Deposit hanya untuk pembelian', 'Saldo deposit dipakai untuk membeli barang dan tidak bisa ditarik tunai.'),
             ('Tempo perlu persetujuan SINOSURE', 'Termasuk Harga MD; hanya bagi pelanggan yang disetujui SINOSURE.')]:
    c.setFillColor(ORANGE); c.rect(18 * mm, yy - 14 * mm, 1.5 * mm, 14 * mm, fill=1, stroke=0)
    c.setFillColor(colors.black); c.setFont('B', 10); c.drawString(23 * mm, yy - 5 * mm, t)
    para(d, 23 * mm, yy - 7 * mm, W - 41 * mm, 9, color=GREY); yy -= 20 * mm
c.setFillColor(NAVY); c.roundRect(18 * mm, 24 * mm, W - 36 * mm, 34 * mm, 4 * mm, fill=1, stroke=0)
c.setFillColor(colors.white); c.setFont('B', 18); c.drawString(26 * mm, 44 * mm, 'Makin cepat, makin murah.')
c.setFillColor(colors.HexColor('#D6E0F2')); c.setFont('R', 9.5); c.drawString(26 * mm, 35 * mm, 'Pesan & tanyakan Harga MD ke sales FINITO.')
c.setFillColor(ORANGE); c.setFont('B', 24); c.drawRightString(W - 26 * mm, 40 * mm, '-7%')
c.setFillColor(colors.white); c.setFont('R', 8); c.drawRightString(W - 26 * mm, 33 * mm, 'dengan deposit Rp 200 jt')
footer(); c.showPage(); c.save()

# ===================== DATA LENGKAP (tabel, landscape) =====================
HS = ParagraphStyle('h', fontName='B', fontSize=7, leading=8.5, textColor=colors.white)
CS = ParagraphStyle('c', fontName='R', fontSize=7, leading=8.5)
TS = ParagraphStyle('t', fontName='B', fontSize=15, leading=19, textColor=NAVY)
BS = ParagraphStyle('b', fontName='R', fontSize=8.5, leading=11.5, textColor=GREY)
H2 = ParagraphStyle('h2', fontName='B', fontSize=11, leading=14, textColor=NAVY, spaceBefore=8, spaceAfter=4, keepWithNext=1)
def lebar(s): return s.translate(str.maketrans('（）：，', '():,'))
head = ['No', 'Foto', 'Model', 'Merek', 'Kategori', 'Gain', 'Frekuensi', 'Imp.', 'VSWR', 'Color box (cm)', 'Isi/ctn', 'Karton (cm)', 'm³/ctn', 'N.W/G.W (kg)']
tab = [[Paragraph(h, HS) for h in head]]
for i, r in enumerate(ant, 1):
    img = RLImage(str(DATA / r['foto'])); iw, ih = img.imageWidth, img.imageHeight; s = min(16 * mm / iw, 13 * mm / ih); img.drawWidth, img.drawHeight = iw * s, ih * s
    tab.append([Paragraph(str(i), CS), img] + [Paragraph(str(v), CS) for v in [
        '<b>' + r['model'] + '</b>', r['merek'], r['kategori'], fmt_gain(r['gain']), fmt_freq(r['frekuensi']), r['impedansi'], r['vswr'],
        nz(r['ukuran_color_box']).replace('cm', '').replace('*', '×'), nz(r['pcs_per_karton']), nz(r['ukuran_karton']).replace('cm', '').replace('*', '×'),
        f"{float(r['cbm_karton']):.3f}" if r['cbm_karton'] else '—',
        f"{r['nw_per_karton_kg']} / {r['gw_per_karton_kg']}" if r['nw_per_karton_kg'] else '—']])
cw_ = [8, 19, 30, 16, 33, 22, 30, 10, 11, 25, 11, 24, 13, 18]
t = Table(tab, colWidths=[x * mm for x in cw_], repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), NAVY), ('GRID', (0, 0), (-1, -1), 0.3, LINE), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                       ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, LIGHT]), ('LEFTPADDING', (0, 0), (-1, -1), 2.5), ('RIGHTPADDING', (0, 0), (-1, -1), 2.5)]))
other = [r for r in rows if r['kategori'].startswith('Produk lain')]
def foot2(cv, d):
    cv.saveState(); cv.setFont('R', 7); cv.setFillColor(GREY)
    cv.drawString(15 * mm, 8 * mm, 'Data Antena TV FINITO & ELSTON · Sumber: data/antena/TV_ANTENNA_TABLE_2026.xlsx (pabrik), data/harga/Harga_Mitra_CAP.pptx')
    cv.drawRightString(282 * mm, 8 * mm, 'Hal. %d' % d.page); cv.restoreState()
st = [Paragraph('Data Lengkap Antena TV FINITO & ELSTON 2026', TS),
      Paragraph(f'{len(ant)} model antena dari tabel parameter pabrik (TV ANTENNA TABLE 2026). Semua antena: impedansi 75 Ω. '
                'Isi per karton dalam set. Berat per karton dalam kg (satuan tidak tertulis di Excel). Volume karton dihitung dari ukuran karton. '
                'Kategori disusun dari parameter dan foto produk. Harga MD per model belum tersedia.', BS), Spacer(1, 4), t,
      Paragraph('Catatan data', H2)]
for r in ant:
    if r['catatan'] and 'Aksesori' not in r['catatan'] and 'Foto sama' not in r['catatan']:
        st.append(Paragraph(f"• <b>{r['model']}</b>: {r['catatan']}", BS))
st.append(Paragraph('• Pemetaan foto ke model untuk baris 14–22 di Excel dicek manual karena posisi gambar tumpang tindih.', BS))
st.append(Paragraph('Produk non-antena dalam tabel pabrik (tidak dimasukkan ke katalog antena)', H2))
for r in other:
    st.append(Paragraph(f"• <b>{r['model']}</b> ({r['kategori'].replace('Produk lain: ', '')}): {lebar(r['parameter_asli'])}. "
                        f"Isi {r['pcs_per_karton']} set/karton, karton {r['ukuran_karton']}, N.W/G.W {r['nw_per_karton_kg']}/{r['gw_per_karton_kg']} kg.", BS))
st.append(Paragraph('Skema harga mitra CAP', H2))
st.append(Paragraph('Harga Anda = Harga MD − potongan. Tempo 90 hari: Harga MD · 60 hari −1% · 30 hari −2% · tunai saat tiba −3%. '
                    'Deposit (dari sisa saldo saat order dikonfirmasi): Rp 50 jt −4% · Rp 100 jt −5% · Rp 150 jt −6% · Rp 200 jt −7%. '
                    'Bonus akhir tahun di atas Rp 1 M / 3 M / 5 M: persentase belum ditetapkan. Harga sama untuk semua toko; deposit tidak bisa ditarik tunai; '
                    'tempo perlu persetujuan SINOSURE.', BS))
SimpleDocTemplate(str(OUT / 'Data_Antena_Finito.pdf'), pagesize=landscape(A4), leftMargin=15 * mm, rightMargin=15 * mm, topMargin=12 * mm, bottomMargin=14 * mm,
                  title='Data Lengkap Antena TV FINITO & ELSTON 2026').build(st, onFirstPage=foot2, onLaterPages=foot2)
print('OK', page[0], 'halaman katalog bernomor')
