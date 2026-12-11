# Usage: python3 build_database.py <file.xlsx> <folder hasil unzip xlsx> <folder output>
import re, json, csv, zipfile, shutil, os, subprocess, sys, html
SRC, XDIR, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT+'/gambar', exist_ok=True)

def dim_id(s):
    s=s.strip()
    if s=='/': return '–'
    s=re.sub(r'cm$','',s)
    return ' × '.join(p.replace('.',',') for p in s.split('*'))+' cm'
def isi_id(s):
    m=re.fullmatch(r'(\d+)套/箱',s); return f'{m.group(1)} set/karton' if m else s

STR_MAP={
 'Ukuran Kotak Warna (Color Box)':'Ukuran Kotak Kemasan (Color Box)',
 '1. 10 A 250 V AC\n2. 880 W':'1. Arus/tegangan: 10 A, 250 V AC\n2. Daya listrik: 880 W',
}
def tr(t):
    if t in STR_MAP: return STR_MAP[t]
    if re.fullmatch(r'\d+套/箱',t): return isi_id(t)
    if t=='/' or re.fullmatch(r'[\d.]+(\*[\d.]+){2}(cm)?',t): return dim_id(t)
    return t

# --- 1. Indonesian xlsx: rewrite shared strings only, keep everything else byte-identical
ss=open(XDIR+'/xl/sharedStrings.xml',encoding='utf-8').read()
def rep(m):
    raw=m.group(2); t=html.unescape(raw); n=tr(t)
    return m.group(1)+(html.escape(n,quote=False) if n!=t else raw)+m.group(3)
ss2=re.sub(r'(<t[^>]*>)([^<]*)(</t>)',rep,ss)
xout=OUT+'/Tabel_Antena_TV_2026_ID.xlsx'
with zipfile.ZipFile(SRC) as zi, zipfile.ZipFile(xout,'w',zipfile.ZIP_DEFLATED) as zo:
    for it in zi.infolist():
        data=ss2.encode('utf-8') if it.filename=='xl/sharedStrings.xml' else zi.read(it.filename)
        zo.writestr(it,data)
shutil.copy(SRC, OUT+'/TV_ANTENNA_TABLE_2026_Indo_asli.xlsx')

# --- 2. database
import openpyxl
ws=openpyxl.load_workbook(SRC).active
imgmap=json.loads(subprocess.check_output(['python3','-I',os.path.join(os.path.dirname(os.path.abspath(__file__)),'peta_gambar.py'),XDIR]))
KAT={'ELSTON EL-77B':'Antena TV luar ruangan (Yagi)','ELSTON EL-77D':'Antena TV luar ruangan (Yagi)','FAD-888LM':'Antena TV luar ruangan (Yagi)',
 'FAD AIR PRO 01':'Antena TV dalam ruangan (tongkat)','FAD-750-2':'Antena TV luar ruangan','FAD-S950':'Antena TV luar ruangan (multi-elemen + booster)',
 'FAD-N880':'Antena TV luar ruangan (Yagi + booster)','ELSTON ES-40':'Antena TV dalam ruangan (tipis)','ELSTON ES-40M':'Penguat sinyal antena USB (booster)',
 'F-4250':'Radio AM/FM/SW','01-HD':'Pengering rambut (hair dryer)','FNT-HC4':'Catokan rambut (hair straightener)'}
def num(s):
    if not s or s=='/': return None
    p=[float(x) for x in re.sub(r'cm$','',s).split('*')]; return {'p_cm':p[0],'l_cm':p[1],'t_cm':p[2]}
rows=[]
for r in range(3,ws.max_row+1):
    g=lambda c: ws[f'{c}{r}'].value
    model=str(g('C')).replace('\n',' / ')
    params=[re.sub(r'^\d+\.\s*','',x) for x in str(g('E')).split('\n')]
    pd={}
    for x in params:
        if ':' in x: k,v=x.split(':',1); pd[k.strip()]=v.strip()
    isi=g('G'); m=re.fullmatch(r'(\d+)套/箱',isi or '')
    slug=re.sub(r'[^A-Za-z0-9]+','-',model).strip('-')
    files=[]
    for i,fn in enumerate(imgmap.get(str(r),[]),1):
        dst=f'{r-2:02d}_{slug}_{i}{os.path.splitext(fn)[1]}'
        shutil.copy(f'{XDIR}/xl/media/{fn}', f'{OUT}/gambar/{dst}'); files.append('gambar/'+dst)
    rows.append({'no':g('A'),'merek':g('B'),'model':model,
        'kategori':KAT.get(model,'Antena TV dalam ruangan (panel)'),
        'gain':pd.get('Gain'),'frekuensi':pd.get('Frekuensi'),'impedansi':pd.get('Impedansi'),'vswr':pd.get('VSWR'),
        'parameter_detail':tr(str(g('E'))).replace('\n','; '),
        'ukuran_kotak_kemasan':tr(g('F')) if g('F') else None,'ukuran_kotak_kemasan_cm':num(g('F')),
        'isi_per_karton':int(m.group(1)) if m else None,
        'ukuran_karton_luar':tr(g('H')) if g('H') else None,'ukuran_karton_luar_cm':num(g('H')),
        'berat_bersih_karton_kg':g('I'),'berat_kotor_karton_kg':g('J'),'gambar':files})
json.dump({'sumber':'TV ANTENNA TABLE 2026 Indo .xlsx','jumlah_produk':len(rows),'produk':rows},
          open(OUT+'/produk_antena.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
cols=['no','merek','model','kategori','gain','frekuensi','impedansi','vswr','parameter_detail','ukuran_kotak_kemasan',
      'isi_per_karton','ukuran_karton_luar','berat_bersih_karton_kg','berat_kotor_karton_kg','gambar']
with open(OUT+'/produk_antena.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(cols)
    for p in rows: w.writerow([' | '.join(p[c]) if c=='gambar' else ('' if p[c] is None else p[c]) for c in cols])
print(len(rows),'produk')
