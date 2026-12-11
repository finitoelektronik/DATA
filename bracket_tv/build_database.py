# Usage: python3 -I build_database.py <TV_BRACKET_TABLE_2026_Indo.xlsx> <folder output>
# Membuat: versi bahasa Indonesia (xlsx), salinan asli, database JSON + CSV, dan folder gambar.
import re, json, csv, zipfile, shutil, os, sys, html, copy
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT + '/gambar', exist_ok=True)

HEADER = {
    'TV BRACKET': 'BRACKET TV',
    'No': 'No',
    'Model': 'Model',
    'Picture': 'Gambar',
    'Detailed Parameters': 'Parameter Detail',
    'PCS/ctn': 'Isi/Karton',
    'out box size': 'Ukuran Karton',
    'N.W/CTN': 'Berat Bersih',
    'G.W/CTN': 'Berat Kotor',
}

def angka(s):  # 45.5 -> 45,5
    return s.replace('.', ',')

def dim_id(s):  # 52.5*37*23.5cm -> 52,5 × 37 × 23,5 cm
    return ' × '.join(angka(p) for p in re.sub(r'cm$', '', s.strip()).split('*')) + ' cm'

def baris_param(line):
    """Terjemahkan satu baris parameter, contoh '2.Screen size:14-42'."""
    m = re.fullmatch(r'(\d+)\.\s*([^:]+):\s*(.*)', line.strip())
    if not m:
        return line
    no, k, v = m.groups()
    k = k.strip().lower()
    if k == 'vesa':
        a, b = v.split('*'); return f'{no}. VESA: {a} × {b} mm'
    if k == 'screen size':
        a, b = v.split('-'); return f'{no}. Ukuran layar: {a}–{b} inci'
    if k == 'tilt':
        return f'{no}. Kemiringan (tilt): {v}'
    if k == 'max load':
        return f'{no}. Beban maksimal: {angka(re.sub(r"kg$", "", v))} kg'
    return line

def tr(t):
    if t in HEADER: return HEADER[t]
    m = re.fullmatch(r'(\d+)套/箱', t)
    if m: return f'{m.group(1)} set/karton'
    if re.fullmatch(r'[\d.]+(\*[\d.]+){2}cm', t): return dim_id(t)
    if re.search(r'\d+\.\s*(VESA|Screen size|Tilt|MAX load)', t):
        return '\n'.join(baris_param(l) if l.strip() else l for l in t.split('\n'))
    return t

# --- 1. xlsx bahasa Indonesia: hanya sharedStrings yang diubah (per run, warna/huruf tetap), sisanya identik
with zipfile.ZipFile(SRC) as zi:
    ss = zi.read('xl/sharedStrings.xml').decode('utf-8')
    def rep(m):
        raw = m.group(2); t = html.unescape(raw); n = tr(t)
        return m.group(1) + (html.escape(n, quote=False) if n != t else raw) + m.group(3)
    ss2 = re.sub(r'(<t[^>]*>)([^<]*)(</t>)', rep, ss)
    xout = OUT + '/Tabel_Bracket_TV_2026_ID.xlsx'
    with zipfile.ZipFile(xout, 'w', zipfile.ZIP_DEFLATED) as zo:
        for it in zi.infolist():
            zo.writestr(copy.copy(it), ss2.encode('utf-8') if it.filename == 'xl/sharedStrings.xml' else zi.read(it.filename))
    # peta gambar: tiap gambar berada di dalam satu baris (anchor "from" row, 0-based)
    d = zi.read('xl/drawings/drawing1.xml').decode()
    rels = dict(re.findall(r'Id="(rId\d+)"[^>]*Target="../media/([^"]+)"',
                           zi.read('xl/drawings/_rels/drawing1.xml.rels').decode()))
    imgmap = {}
    for a in re.findall(r'<xdr:twoCellAnchor.*?</xdr:twoCellAnchor>', d, re.S):
        r = int(re.search(r'<xdr:row>(\d+)</xdr:row>', a).group(1)) + 1
        imgmap.setdefault(r, []).append(rels[re.search(r'r:embed="(rId\d+)"', a).group(1)])
    media = {n: zi.read('xl/media/' + n) for n in set(sum(imgmap.values(), []))}
if os.path.abspath(SRC) != os.path.abspath(OUT + '/TV_BRACKET_TABLE_2026_Indo_asli.xlsx'):
    shutil.copy(SRC, OUT + '/TV_BRACKET_TABLE_2026_Indo_asli.xlsx')

# --- 2. database
import openpyxl
ws = openpyxl.load_workbook(SRC).active
# Kategori ditentukan dari gambar + parameter (tidak tertulis di file asli)
KAT = {
    'CF-1442': 'Bracket dinding miring (tilt)', 'CF-2660': 'Bracket dinding miring (tilt)',
    'CFX-1450': 'Bracket dinding lengan ayun (full motion)', 'CFX-1455': 'Bracket dinding lengan ayun (full motion)',
    'SB-1442': 'Bracket dinding miring (tilt)',
    'TB-1042': 'Bracket dinding tetap (fixed)', 'TB-2060': 'Bracket dinding tetap (fixed)',
    'QB-1045': 'Bracket dinding miring (tilt)', 'QB-3260': 'Bracket dinding miring (tilt)',
    'QBX-1045': 'Bracket dinding lengan ayun (full motion)', 'QBX-3260': 'Bracket dinding lengan ayun (full motion)',
    'FB-1045': 'Bracket dinding miring (tilt)',
    'PH-1442': 'Bracket dinding miring (tilt)', 'PH-2660': 'Bracket dinding miring (tilt)',
    'PX-1442': 'Bracket dinding miring (tilt)', 'PX-2660': 'Bracket dinding miring (tilt)',
    'PX-1045': 'Bracket dinding miring (tilt)',
    'JP-1445': 'Bracket dinding miring (tilt)', 'JP-2660': 'Bracket dinding miring (tilt)',
    'AVA1500-60-1P': 'Stand TV beroda (trolley)', 'AV-1500': 'Stand TV beroda (trolley)',
    'AV-1700': 'Stand TV beroda (trolley)', 'AV-1800': 'Stand TV beroda (trolley)',
}
GAMBAR_KEMASAN = {'QB-1045', 'QB-3260', 'QBX-1045', 'QBX-3260', 'PX-1442', 'PX-2660'}

# Merek per awalan model (urutan penting: awalan lebih panjang dulu)
#  - dari pengguna 11 Des 2026: CF/SB/TB = Finito, PH = Phoenix, FB = First by quality, JP = Jupiter, AV = Quality
#  - dari gambar kotak kemasan: QB/QBX = Quality, PX = Polax
#  - CFX diikutkan ke Finito (awalan CF)
MEREK = [('CFX', 'Finito', 'awalan CF (dianggap sama dengan CF)'), ('CF', 'Finito', 'pengguna'),
         ('SB', 'Finito', 'pengguna'), ('TB', 'Finito', 'pengguna'), ('PH', 'Phoenix', 'pengguna'),
         ('FB', 'First by quality', 'pengguna'), ('JP', 'Jupiter', 'pengguna'), ('AV', 'Quality', 'pengguna'),
         ('QB', 'Quality', 'gambar kotak kemasan'), ('PX', 'Polax', 'gambar kotak kemasan')]
def merek(model):
    for awal, m, src in MEREK:
        if model.startswith(awal): return m, src
    return None, None

def ukuran(s):
    p = [float(x) for x in re.sub(r'cm$', '', s).split('*')]
    return {'p_cm': p[0], 'l_cm': p[1], 't_cm': p[2]}

rows = []
for r in range(3, ws.max_row + 1):
    g = lambda c: ws[f'{c}{r}'].value
    if g('B') is None: continue
    model = str(g('B')).strip()
    pr = {}
    for line in str(g('D')).split('\n'):
        m = re.fullmatch(r'\d+\.\s*([^:]+):\s*(.*)', line.strip())
        if m: pr[m.group(1).strip().lower()] = m.group(2).strip()
    va, vb = (int(x) for x in pr['vesa'].split('*'))
    sa, sb = (int(x) for x in pr['screen size'].split('-'))
    isi = re.fullmatch(r'(\d+)套/箱', g('E'))
    slug = re.sub(r'[^A-Za-z0-9]+', '-', model).strip('-')
    files = []
    for i, fn in enumerate(imgmap.get(r, []), 1):
        dst = f'{r-2:02d}_{slug}_{i}{os.path.splitext(fn)[1].replace(".jpeg", ".jpg")}'
        open(f'{OUT}/gambar/{dst}', 'wb').write(media[fn]); files.append('gambar/' + dst)
    rows.append({
        'no': g('A'), 'merek': merek(model)[0], 'sumber_merek': merek(model)[1], 'model': model, 'kategori': KAT.get(model),
        'vesa_mm': f'{va} × {vb}', 'vesa_maks_lebar_mm': va, 'vesa_maks_tinggi_mm': vb,
        'ukuran_layar_inci': f'{sa}–{sb}', 'layar_min_inci': sa, 'layar_maks_inci': sb,
        'kemiringan': pr.get('tilt'),
        'beban_maks_kg': (lambda x: int(x) if x.is_integer() else x)(float(re.sub(r'kg$', '', pr['max load']))),
        'parameter_detail': tr(str(g('D'))).replace('\n', '; '),
        'isi_per_karton': int(isi.group(1)) if isi else None,
        'ukuran_karton_luar': dim_id(g('F')), 'ukuran_karton_luar_cm': ukuran(g('F')),
        'berat_bersih_karton_kg': g('G'), 'berat_kotor_karton_kg': g('H'),
        'gambar': files,
        'jenis_gambar': 'kotak kemasan' if model in GAMBAR_KEMASAN else 'produk',
    })

# Model dengan parameter, kemasan, dan berat sama = jenis yang sama, beda merek (konfirmasi pengguna 11 Des 2026)
grup = {}
for p in rows:
    k = (p['parameter_detail'], p['isi_per_karton'], p['ukuran_karton_luar'], p['berat_bersih_karton_kg'], p['berat_kotor_karton_kg'])
    grup.setdefault(k, []).append(p['model'])
for p in rows:
    k = (p['parameter_detail'], p['isi_per_karton'], p['ukuran_karton_luar'], p['berat_bersih_karton_kg'], p['berat_kotor_karton_kg'])
    p['jenis_sama_beda_merek'] = [m for m in grup[k] if m != p['model']]

json.dump({'sumber': 'TV_BRACKET_TABLE_2026_Indo.xlsx', 'jumlah_produk': len(rows), 'produk': rows},
          open(OUT + '/produk_bracket.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
cols = ['no', 'merek', 'model', 'kategori', 'vesa_mm', 'ukuran_layar_inci', 'kemiringan', 'beban_maks_kg', 'isi_per_karton',
        'ukuran_karton_luar', 'berat_bersih_karton_kg', 'berat_kotor_karton_kg', 'jenis_gambar', 'sumber_merek', 'jenis_sama_beda_merek', 'gambar']
with open(OUT + '/produk_bracket.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f); w.writerow(cols)
    for p in rows:
        w.writerow([', '.join(p[c]) if c == 'jenis_sama_beda_merek' else ' | '.join(p[c]) if c == 'gambar' else ('' if p[c] is None else p[c]) for c in cols])
print(len(rows), 'produk')
