"""Ekstrak data & foto dari data/antena/TV_ANTENNA_TABLE_2026.xlsx
-> data/antena/antena.csv dan data/antena/foto/*.jpg

Pemakaian (dari root repo):  python3 dokumen/antena/sumber/ekstrak_excel.py
Pemetaan foto -> model dicek manual (posisi gambar di Excel baris 14-22 tumpang tindih).
"""
import csv, io, re, zipfile
from pathlib import Path
import openpyxl
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
XLSX = ROOT / 'data/antena/TV_ANTENNA_TABLE_2026.xlsx'
OUT = ROOT / 'data/antena'

# baris Excel -> (foto utama, [aksesori], kategori, catatan)
PETA = {
 3: ('image14.png', [], 'Yagi outdoor', ''),
 4: ('image15.png', [], 'Yagi outdoor', ''),
 5: ('image17.png', [], 'Yagi outdoor', 'PCS/ctn, ukuran karton dan berat belum diisi di Excel'),
 6: ('image18.png', [], 'Panel dua pita (VHF+UHF)', ''),
 7: ('image19.png', [], 'Panel dua pita (VHF+UHF)', ''),
 8: ('image16.png', [], 'Panel dua pita (VHF+UHF)', ''),
 9: ('image20.png', [], 'Panel pasif', 'Foto sama dengan FAD-25L PRO'),
 10: ('image20.png', [], 'Panel aktif gain tinggi', 'Foto sama dengan FAD-25L'),
 11: ('image21.png', [], 'Antena mini (batang)', 'Ukuran color box tanpa satuan di Excel (dianggap cm)'),
 12: ('image22.png', [], 'Panel pasif', 'Foto sama dengan ELSTON-C600 Pro'),
 13: ('image22.png', [], 'Panel aktif gain tinggi', 'Foto sama dengan ELSTON-C600'),
 14: ('image13.png', ['image4.png'], 'Panel aktif gain tinggi', 'Aksesori: adaptor daya'),
 15: ('image3.png', ['image4.png'], 'Panel aktif gain tinggi', 'Aksesori: adaptor daya. Foto panel sama dengan F16C'),
 16: ('image1.png', ['image2.png'], 'Panel aktif gain tinggi', 'Aksesori: kabel booster USB'),
 17: ('image3.png', ['image2.png'], 'Panel aktif gain tinggi', 'Aksesori: kabel booster USB. Foto panel sama dengan F18C-2'),
 18: ('image5.png', ['image11.png'], 'Outdoor "UFO" (dipasang di tiang)', 'Aksesori: adaptor daya. Logo di foto: Elston'),
 19: ('image8.png', ['image6.png', 'image7.png'], 'Outdoor dengan rotor', 'Aksesori: kotak kontrol rotor dan remote'),
 20: ('image12.png', ['image7.png'], 'Outdoor dengan rotor', 'Aksesori: remote'),
 21: ('image10.png', [], 'Antena tipis (flat)', 'Foto sama dengan ES-40M'),
 22: ('image10.png', ['image9.png'], 'Antena tipis (flat)', 'Aksesori: amplifier USB'),
 23: ('image23.png', [], 'Produk lain: radio', 'Bukan antena. No. di Excel tertulis 20 (salah urut)'),
 24: ('image24.jpeg', [], 'Produk lain: hair dryer', 'Bukan antena. No. di Excel tertulis 20 (salah urut)'),
 25: ('image25.png', [], 'Produk lain: catok / hair curler', 'Bukan antena. No. di Excel tertulis 20 (salah urut)'),
}

def slug(s): return re.sub(r'[^A-Za-z0-9]+', '-', s).strip('-')

def simpan_foto(z, nama, tujuan):
    im = Image.open(io.BytesIO(z.read('xl/media/' + nama)))
    if nama == 'image16.png':  # FAD-ID300: ada garis merah di tepi gambar asli
        im = im.crop((14, 14, im.width - 14, im.height - 14))
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[3]); im = bg
    else:
        im = im.convert('RGB')
    # potong tepi putih
    g = im.convert('L').point(lambda v: 0 if v > 245 else 255); box = g.getbbox()
    if box:
        pad = 20; box = (max(0, box[0]-pad), max(0, box[1]-pad), min(im.width, box[2]+pad), min(im.height, box[3]+pad)); im = im.crop(box)
    im.thumbnail((1400, 1400))
    tujuan.parent.mkdir(parents=True, exist_ok=True); im.save(tujuan, 'JPEG', quality=88)

def ambil(param, kunci):
    m = re.search(kunci + r'\s*[:：]\s*([^\n]+)', param, re.I); return m.group(1).strip() if m else ''

def cbm(s):
    n = re.findall(r'[\d.]+', s or '')
    return round(float(n[0])*float(n[1])*float(n[2])/1e6, 4) if len(n) == 3 else ''

ws = openpyxl.load_workbook(XLSX).active
z = zipfile.ZipFile(XLSX)
baris = []
for r in range(3, ws.max_row + 1):
    v = [ws.cell(r, c).value for c in range(1, 10)]
    if not v[1]: continue
    model = ' '.join(str(v[1]).split())
    foto, aks, kat, cat = PETA[r]
    s = slug(model)
    simpan_foto(z, foto, OUT / 'foto' / f'{s}.jpg')
    aks_files = []
    for i, a in enumerate(aks, 1):
        p = OUT / 'foto/aksesori' / f'{s}_aksesori{i}.jpg'; simpan_foto(z, a, p); aks_files.append(str(p.relative_to(OUT)))
    param = str(v[3] or '')
    pcs = str(v[5] or '').replace('套/箱', '').strip()
    baris.append({
        'no_excel': v[0], 'baris_excel': r, 'model': model,
        'merek': 'ELSTON' if 'ELSTON' in model.upper() else 'FINITO',
        'kategori': kat,
        'gain': ambil(param, 'Gain'), 'frekuensi': ambil(param, 'Frequency'),
        'impedansi': ambil(param, 'Impedance'), 'vswr': ambil(param, 'VSWR'),
        'parameter_asli': param.replace('\n', ' | '),
        'ukuran_color_box': v[4] or '', 'pcs_per_karton': pcs,
        'ukuran_karton': v[6] or '', 'cbm_karton': cbm(v[6]) if v[6] not in (None, '/') else '',
        'nw_per_karton_kg': v[7] if v[7] is not None else '', 'gw_per_karton_kg': v[8] if v[8] is not None else '',
        'foto': f'foto/{s}.jpg', 'foto_aksesori': ';'.join(aks_files), 'catatan': cat,
    })
with open(OUT / 'antena.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(baris[0])); w.writeheader(); w.writerows(baris)
print(len(baris), 'baris ditulis ke', OUT / 'antena.csv')
