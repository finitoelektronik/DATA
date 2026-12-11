"""Katalog Produk FINITO & ELSTON 2026 (tanpa harga / program promo).

Pemakaian (dari root repo):
    python3 -I katalog/sumber/buat_katalog.py
Hasil: katalog/Katalog_Produk_Finito_Elston_2026.pdf

Sumber data:
  - antena_tv/produk_antena.json        (TV ANTENNA TABLE 2026 Indo, pabrik)  -> antena + radio, hair dryer, catok
  - data/antena/foto/                    (foto antena latar putih, pemetaan foto sudah dicek manual)
  - bracket_tv/produk_bracket.json      (TV BRACKET TABLE 2026 Indo, pabrik)   -> bracket merek Finito
  - katalog/sumber/aset/RC-002.jpg + spesifikasi dari brosur RC-002 (220 V, 500 W, 50 Hz)
"""
import json, re, html, os, subprocess, tempfile, shutil
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'katalog/sumber'
OUT_PDF = ROOT / 'katalog/Katalog_Produk_Finito_Elston_2026.pdf'
TMP = Path(tempfile.mkdtemp(prefix='katalog_'))
(TMP / 'img').mkdir()

def e(s): return html.escape(str(s))
def slug(s): return re.sub(r'[^A-Za-z0-9]+', '-', s).strip('-')
def kg(x): return '–' if x in (None, '') else (f'{x:g}'.replace('.', ',') + ' kg')

_n = [0]
def foto(path, maxpx=900):
    """Salin foto ke folder build: latar transparan -> putih, tepi putih dipotong, diperkecil."""
    im = Image.open(path)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); im = bg
    im = im.convert('RGB')
    diff = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > 18 else 0)
    box = diff.getbbox()
    if box:
        pad = int(max(im.size) * 0.02)
        im = im.crop((max(0, box[0] - pad), max(0, box[1] - pad), min(im.width, box[2] + pad), min(im.height, box[3] + pad)))
    im.thumbnail((maxpx, maxpx))
    _n[0] += 1; name = f'img/{_n[0]:03d}.jpg'; im.save(TMP / name, quality=86)
    return name

# ------------------------------------------------------------------ data
ant = {p['model']: p for p in json.load(open(ROOT / 'antena_tv/produk_antena.json', encoding='utf-8'))['produk']}
brk = [p for p in json.load(open(ROOT / 'bracket_tv/produk_bracket.json', encoding='utf-8'))['produk'] if p['merek'] == 'Finito']

def foto_antena(model):
    s = slug(model.replace(' / ', ' '))
    utama = ROOT / 'data/antena/foto' / f'{s}.jpg'
    aks = sorted((ROOT / 'data/antena/foto/aksesori').glob(f'{s}_aksesori*.jpg'))
    return utama, aks

JENIS_ANTENA = {
    'ELSTON EL-77B': 'Antena Yagi luar ruangan', 'ELSTON EL-77D': 'Antena Yagi luar ruangan',
    'FAD-888LM': 'Antena Yagi luar ruangan', 'FAD-750-2': 'Antena luar ruangan, dipasang di tiang',
    'FAD-S950': 'Antena luar ruangan multi-elemen', 'FAD-N880': 'Antena Yagi luar ruangan',
    'FAD-600': 'Antena panel dalam ruangan, VHF + UHF', 'FAD-600Z': 'Antena panel dalam ruangan, VHF + UHF',
    'FAD-ID300': 'Antena panel dalam ruangan, VHF + UHF',
    'ELSTON ES-40': 'Antena tipis dalam ruangan', 'ELSTON ES-40M': 'Antena tipis dalam ruangan + penguat USB',
    'FAD AIR PRO 01': 'Antena mini dalam ruangan (tongkat)',
}

def kartu_antena(model):
    p = ant[model]; utama, aks = foto_antena(model)
    spek = [('Gain', p['gain']), ('Frekuensi', p['frekuensi']), ('Impedansi', p['impedansi']), ('VSWR', p['vswr'])]
    kemasan = [('Kotak', p['ukuran_kotak_kemasan']),
               ('Isi/karton', f"{p['isi_per_karton']} set" if p['isi_per_karton'] else '–'),
               ('Karton', p['ukuran_karton_luar']),
               ('Berat bersih/kotor', f"{kg(p['berat_bersih_karton_kg'])} / {kg(p['berat_kotor_karton_kg'])}"
                if p['berat_bersih_karton_kg'] else '–')]
    return dict(merek=p['merek'], model=model, jenis=JENIS_ANTENA.get(model, 'Antena panel dalam ruangan'),
                foto=foto(utama), aks=[foto(a, 400) for a in aks], spek=spek, kemasan=kemasan)

def kartu_bracket(p):
    jenis = {'Bracket dinding miring (tilt)': 'Bracket TV dinding, bisa dimiringkan (tilt)',
             'Bracket dinding lengan ayun (full motion)': 'Bracket TV dinding lengan ayun (full motion)',
             'Bracket dinding tetap (fixed)': 'Bracket TV dinding tetap (fixed)'}[p['kategori']]
    spek = [('VESA maks.', p['vesa_mm'] + ' mm'), ('Ukuran layar', p['ukuran_layar_inci'] + ' inci')]
    if p['kemiringan']: spek.append(('Kemiringan', p['kemiringan']))
    spek.append(('Beban maks.', kg(p['beban_maks_kg'])))
    kemasan = [('Isi/karton', f"{p['isi_per_karton']} set"), ('Karton', p['ukuran_karton_luar']),
               ('Berat bersih/kotor', f"{kg(p['berat_bersih_karton_kg'])} / {kg(p['berat_kotor_karton_kg'])}")]
    return dict(merek='Finito', model=p['model'], jenis=jenis, foto=foto(ROOT / 'bracket_tv' / p['gambar'][0]),
                aks=[], spek=spek, kemasan=kemasan)

def spek_dari_detail(detail):
    rows = []
    for part in detail.split('; '):
        part = re.sub(r'^\d+\.\s*', '', part)
        if ':' in part: k, v = part.split(':', 1); rows.append((k.strip(), v.strip()))
        else: rows.append(('Fitur', part))
    return rows

def kartu_lain(model, jenis, spek=None):
    p = ant[model]; utama, _ = foto_antena(model)
    kemasan = [('Kotak', p['ukuran_kotak_kemasan'] or '–'),
               ('Isi/karton', f"{p['isi_per_karton']} pcs" if p['isi_per_karton'] else '–'),
               ('Karton', p['ukuran_karton_luar']),
               ('Berat bersih/kotor', f"{kg(p['berat_bersih_karton_kg'])} / {kg(p['berat_kotor_karton_kg'])}")]
    return dict(merek='Finito', model=model, jenis=jenis, foto=foto(utama), aks=[],
                spek=spek or spek_dari_detail(p['parameter_detail']), kemasan=kemasan)

rc002 = dict(merek='Finito', model='RC-002', jenis='Penanak Nasi Listrik Multi Fungsi',
             foto=foto(SRC / 'aset/RC-002.jpg'), aks=[],
             spek=[('Daya', '500 W'), ('Tegangan', '220 V, 50 Hz'),
                   ('Fungsi', 'Masak nasi, masak bubur, hot pot, jaga hangat'),
                   ('Panci dalam', 'Anti lengket, tidak bisa dilepas')],
             kemasan=[('Isi kardus', '1 unit (dengan tutup), buku petunjuk, kartu garansi')])

BAGIAN = [
    ('Antena TV Luar Ruangan', 'Antena Yagi dan antena luar ruangan untuk dipasang di tiang atau atap.',
     [kartu_antena(m) for m in ['FAD-888LM', 'FAD-N880', 'FAD-S950', 'FAD-750-2', 'ELSTON EL-77B', 'ELSTON EL-77D']]),
    ('Antena TV Dalam Ruangan — Panel', 'Antena panel untuk diletakkan di meja atau ditempel di dinding.',
     [kartu_antena(m) for m in ['FAD-600', 'FAD-600Z', 'FAD-ID300', 'FAD-25L', 'FAD-25L PRO', 'Finito F18C-2 / ADK-01',
                                 'Finito F16C', 'ELSTON-C600', 'ELSTON-C600 Pro', 'ELSTON EL-101-1', 'ELSTON EL-101-2']]),
    ('Antena TV Tipis & Mini', 'Antena ringkas untuk dalam ruangan.',
     [kartu_antena(m) for m in ['FAD AIR PRO 01', 'ELSTON ES-40', 'ELSTON ES-40M']]),
    ('Bracket TV', 'Bracket dinding untuk TV LCD / LED, model tetap, miring, dan lengan ayun.',
     [kartu_bracket(p) for p in sorted(brk, key=lambda p: ['TB', 'SB', 'CF-', 'CFX'].index(
         next(k for k in ['TB', 'SB', 'CFX', 'CF-'] if p['model'].startswith(k))))]),
    ('Elektronik Rumah Tangga', 'Peralatan dapur, radio, dan perawatan rambut.',
     [rc002,
      kartu_lain('F-4250', 'Radio 3 band AM / FM / SW',
                 [('Pita', 'AM / FM / SW'), ('Frekuensi', 'AM 530–1600 kHz · FM 88–108 MHz · SW 3,0–12 MHz'),
                  ('Sumber daya', 'AC 220 V / 50 Hz · DC 3 V (baterai UM-1 × 2)')]),
      kartu_lain('01-HD', 'Pengering rambut (hair dryer)',
                 [('Daya', '880 W'), ('Arus / tegangan', '10 A, 250 V AC')]),
      kartu_lain('FNT-HC4', 'Catok rambut')]),
]

# ------------------------------------------------------------------ HTML
CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Inter', 'DejaVu Sans', sans-serif; color: #1B2333; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; background: #fff; }
.hd { height: 30mm; background: #0B2E6B; color: #fff; padding: 9mm 14mm 0; position: relative; }
.hd::after { content: ''; position: absolute; left: 0; right: 0; bottom: -1.4mm; height: 1.4mm; background: #F28C1E; }
.hd .no { color: #F28C1E; font-weight: 700; font-size: 9pt; letter-spacing: .12em; }
.hd h1 { font-size: 19pt; font-weight: 800; margin-top: 1mm; }
.hd .br { position: absolute; right: 14mm; top: 9mm; font-weight: 800; font-size: 10pt; letter-spacing: .14em; }
.hd .br i { color: #F28C1E; font-style: normal; }
.lead { margin: 6mm 14mm 0; font-size: 9pt; color: #5A6270; }
.grid { position: absolute; top: 44mm; left: 14mm; right: 14mm; bottom: 18mm; display: grid;
        grid-template-columns: 1fr 1fr; grid-template-rows: repeat(3, 1fr); gap: 5mm; }
.card { border: .3mm solid #D5DCE8; border-radius: 3mm; display: flex; flex-direction: column; overflow: hidden; }
.card .top { display: flex; height: 31mm; background: #F5F8FC; border-bottom: .3mm solid #E3E9F2; }
.card .ph { flex: 1; display: flex; align-items: center; justify-content: center; padding: 2.5mm; background: #fff; }
.card .ph img { max-width: 100%; max-height: 26mm; object-fit: contain; }
.card .aks { width: 15mm; display: flex; flex-direction: column; gap: 1.2mm; padding: 2mm 1.5mm; background: #fff; border-left: .3mm dashed #E3E9F2; }
.card .aks img { width: 100%; max-height: 8mm; object-fit: contain; }
.card .aks span { font-size: 5pt; color: #8A93A3; text-align: center; }
.card .bd { padding: 2.4mm 3.2mm 2.6mm; flex: 1; display: flex; flex-direction: column; }
.badge { display: inline-block; font-size: 6.4pt; font-weight: 800; letter-spacing: .1em; color: #fff; padding: .5mm 1.8mm; border-radius: 1mm; }
.badge.Finito { background: #F28C1E; } .badge.Elston { background: #0E8C7F; }
.mt { display: flex; align-items: center; justify-content: space-between; gap: 2mm; }
.model { font-size: 12pt; font-weight: 800; color: #0B2E6B; line-height: 1.1; }
.jenis { font-size: 7.2pt; color: #5A6270; margin: .5mm 0 1.2mm; }
table.sp { width: 100%; border-collapse: collapse; font-size: 7.3pt; }
table.sp td { padding: .35mm 0; border-bottom: .2mm solid #EEF2F7; vertical-align: top; }
table.sp td:first-child { color: #5A6270; width: 42%; padding-right: 1.5mm; }
table.sp td:last-child { font-weight: 600; }
.kem { margin-top: auto; padding-top: 1.4mm; }
.kem .t { font-size: 6.2pt; font-weight: 800; letter-spacing: .1em; color: #1F5FD1; margin-bottom: .3mm; }
.kem .g { display: grid; grid-template-columns: 1fr 1fr; column-gap: 2mm; row-gap: .5mm; font-size: 6.5pt; }
.kem .g div { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.kem .g div.w { grid-column: span 2; white-space: normal; }
.kem .g span { color: #5A6270; }
.ft { position: absolute; left: 14mm; right: 14mm; bottom: 8mm; border-top: .3mm solid #D5DCE8; padding-top: 2mm;
      font-size: 7pt; color: #8A93A3; display: flex; justify-content: space-between; }
/* sampul */
.cover { background: #0B2E6B; color: #fff; }
.cover .logo { position: absolute; left: 14mm; top: 14mm; width: 30mm; background: #fff; border-radius: 3mm; padding: 2.5mm; }
.cover .brands { position: absolute; right: 14mm; top: 20mm; font-weight: 800; font-size: 13pt; letter-spacing: .18em; }
.cover .brands i { color: #F28C1E; font-style: normal; }
.cover .hero { position: absolute; left: 14mm; right: 14mm; top: 52mm; height: 140mm; background: #fff; border-radius: 6mm;
               display: grid; grid-template-columns: 1.3fr 1fr; grid-template-rows: 1fr 1fr; gap: 3mm; padding: 7mm; }
.cover .hero div { display: flex; align-items: center; justify-content: center; min-height: 0; min-width: 0; overflow: hidden; }
.cover .hero img { max-width: 100%; max-height: 60mm; object-fit: contain; }
.cover .hero .big img { max-height: 124mm; }
.cover .hero .big { grid-row: span 2; }
.cover .bar { position: absolute; left: 14mm; top: 206mm; width: 16mm; height: 2mm; background: #F28C1E; }
.cover h1 { position: absolute; left: 14mm; top: 212mm; font-size: 36pt; font-weight: 800; line-height: 1.05; }
.cover h2 { position: absolute; left: 14mm; top: 246mm; font-size: 16pt; font-weight: 700; color: #F28C1E; }
.cover .sub { position: absolute; left: 14mm; right: 14mm; top: 258mm; font-size: 10pt; color: #D6E0F2; line-height: 1.5; }
/* daftar isi */
.toc { margin: 10mm 14mm 0; }
.toc h3 { font-size: 10pt; font-weight: 800; color: #0B2E6B; margin: 6mm 0 2mm; letter-spacing: .04em; }
.toc table { width: 100%; border-collapse: collapse; font-size: 9pt; }
.toc td { padding: 1.8mm 0; border-bottom: .25mm solid #E3E9F2; }
.toc td.n { text-align: right; color: #5A6270; width: 18mm; }
.toc td.c { width: 22mm; color: #5A6270; }
.brandbox { display: grid; grid-template-columns: 1fr 1fr; gap: 5mm; margin: 2mm 14mm 0; }
.brandbox > div { border: .3mm solid #D5DCE8; border-radius: 3mm; padding: 4mm 4.5mm; }
.brandbox h4 { font-size: 11pt; font-weight: 800; margin: 1.6mm 0 1.6mm; color: #0B2E6B; }
.brandbox p { font-size: 7.6pt; line-height: 1.55; color: #3A4354; }
.brandbox b { color: #1B2333; }
/* tabel ringkas */
table.ring { margin: 7mm 14mm 0; width: calc(100% - 28mm); border-collapse: collapse; font-size: 6.9pt; }
table.ring th { background: #0B2E6B; color: #fff; text-align: left; padding: 1.5mm 1.5mm; font-weight: 700; }
table.ring td { padding: 1.05mm 1.5mm; border-bottom: .2mm solid #E3E9F2; }
table.ring tr.sec td { background: #EEF3FB; font-weight: 800; color: #0B2E6B; padding-top: 1.5mm; }
table.ring td.r { text-align: right; white-space: nowrap; }
.note { margin: 3mm 14mm 0; font-size: 7pt; color: #5A6270; }
"""

pages = []; hal = [0]
def ft():
    hal[0] += 1
    return f'<div class="ft"><span>Katalog Produk FINITO · ELSTON 2026</span><span>{hal[0]}</span></div>'
def hd(no, judul):
    return f'<div class="hd"><div class="no">{e(no)}</div><h1>{e(judul)}</h1><div class="br">FINITO <i>·</i> ELSTON</div></div>'

def kartu_html(k):
    aks = ''
    if k['aks']:
        aks = '<div class="aks"><span>Kelengkapan</span>' + ''.join(f'<img src="{a}">' for a in k['aks']) + '</div>'
    sp = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in k['spek'])
    km = ''.join(f'<div class="{"w" if len(v) > 34 else ""}"><span>{e(a)}:</span> {e(v)}</div>' for a, v in k['kemasan'])
    return (f'<div class="card"><div class="top"><div class="ph"><img src="{k["foto"]}"></div>{aks}</div>'
            f'<div class="bd"><div class="mt"><div class="model">{e(k["model"])}</div><span class="badge {k["merek"]}">{e(k["merek"].upper())}</span></div>'
            f'<div class="jenis">{e(k["jenis"])}</div>'
            f'<table class="sp">{sp}</table><div class="kem"><div class="t">KEMASAN</div><div class="g">{km}</div></div></div></div>')

# halaman isi dihitung dulu: sampul=1, daftar isi=2, bagian mulai 3
mulai = {}; p = 3
for i, (judul, _, items) in enumerate(BAGIAN):
    mulai[judul] = p; p += (len(items) + 5) // 6
hal_tabel = p

# sampul
byname = {k['model']: k for _, _, it in BAGIAN for k in it}
hero = [byname['FAD-N880'], byname['FAD-600'], byname['CF-1442']]
pages.append(f'''<div class="page cover"><img class="logo" src="{foto(SRC / 'aset/logo-finito.png', 500)}">
<div class="brands">FINITO <i>·</i> ELSTON</div>
<div class="hero"><div class="big"><img src="{hero[0]['foto']}"></div><div><img src="{hero[1]['foto']}"></div><div><img src="{hero[2]['foto']}"></div></div>
<div class="bar"></div><h1>Katalog Produk</h1><h2>Edisi 2026</h2>
<div class="sub">Antena TV · Bracket TV · Elektronik Rumah Tangga<br>{sum(len(i) for _, _, i in BAGIAN)} model · spesifikasi dan data kemasan dari pabrik</div></div>''')
hal[0] = 1

# daftar isi
def daftar_merek(merek):
    out = []
    for judul, _, items in BAGIAN:
        ms = [k['model'] for k in items if k['merek'] == merek]
        if ms: out.append(f'<b>{e(judul)}</b> ({len(ms)}): {e(", ".join(ms))}')
    return '<br>'.join(out)
toc = ''.join(f'<tr><td>{e(j)}</td><td class="c">{len(it)} model</td><td class="n">hal. {mulai[j]}</td></tr>' for j, _, it in BAGIAN)
toc += f'<tr><td>Tabel ringkas spesifikasi &amp; kemasan</td><td class="c"></td><td class="n">hal. {hal_tabel}</td></tr>'
nF = sum(1 for _, _, it in BAGIAN for k in it if k['merek'] == 'Finito'); nE = sum(1 for _, _, it in BAGIAN for k in it if k['merek'] == 'Elston')
pages.append(f'''<div class="page">{hd('DAFTAR ISI', 'Daftar Produk')}
<div class="toc"><h3>ISI KATALOG</h3><table>{toc}</table><h3>PRODUK PER MEREK</h3></div>
<div class="brandbox"><div><span class="badge Finito">FINITO</span><h4>{nF} model</h4><p>{daftar_merek('Finito')}</p></div>
<div><span class="badge Elston">ELSTON</span><h4>{nE} model</h4><p>{daftar_merek('Elston')}</p></div></div>{ft()}</div>''')

# halaman produk
for i, (judul, lead, items) in enumerate(BAGIAN, 1):
    for j in range(0, len(items), 6):
        lanj = ' (lanjutan)' if j else ''
        pages.append(f'<div class="page">{hd(f"BAGIAN {i:02d}", judul + lanj)}<p class="lead">{e(lead)}</p>'
                     f'<div class="grid">{"".join(kartu_html(k) for k in items[j:j+6])}</div>{ft()}</div>')

# tabel ringkas
def ringkas(k):
    sp = dict(k['spek']); km = dict(k['kemasan'])
    if 'Gain' in sp: inti = f"Gain {sp['Gain']} · {sp['Frekuensi']}"
    elif 'VESA maks.' in sp: inti = f"VESA {sp['VESA maks.']} · {sp['Ukuran layar']} · maks. {sp['Beban maks.']}"
    else: inti = ' · '.join(v for a, v in k['spek'][:2])
    berat = km.get('Berat bersih/kotor', '–')
    return (f'<tr><td><b>{e(k["model"])}</b></td><td>{e(k["merek"])}</td><td>{e(inti)}</td>'
            f'<td class="r">{e(km.get("Isi/karton", "–"))}</td><td class="r">{e(km.get("Karton", "–"))}</td><td class="r">{e(berat)}</td></tr>')
rows = ''.join(f'<tr class="sec"><td colspan="6">{e(j)}</td></tr>' + ''.join(ringkas(k) for k in it) for j, _, it in BAGIAN)
pages.append(f'''<div class="page">{hd('RINGKASAN', 'Tabel Ringkas Spesifikasi & Kemasan')}
<table class="ring"><tr><th>Model</th><th>Merek</th><th>Spesifikasi utama</th><th class="r">Isi/karton</th><th class="r">Ukuran karton</th><th class="r">Berat bersih / kotor</th></tr>{rows}</table>
<p class="note">Tanda “–” berarti data belum tersedia dari pabrik.</p>{ft()}</div>''')

doc = f'<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><title>Katalog Produk FINITO · ELSTON 2026</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
(TMP / 'katalog.html').write_text(doc, encoding='utf-8')
subprocess.run(['node', str(SRC / 'cetak_pdf.js'), str(TMP / 'katalog.html'), str(OUT_PDF)], check=True)
if os.environ.get('SIMPAN_HTML'): print('HTML:', TMP / 'katalog.html')
else: shutil.rmtree(TMP)
print('OK', OUT_PDF.relative_to(ROOT), len(pages), 'halaman')
