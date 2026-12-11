# Database Bracket TV 2026

Sumber: `TV_BRACKET_TABLE_2026_Indo.xlsx` (23 produk: 19 bracket dinding + 4 stand TV beroda, 23 gambar).
Disusun dengan cara yang sama seperti database Antena TV 2026.

| File | Isi |
|---|---|
| `Tabel_Bracket_TV_2026_ID.xlsx` | Versi bahasa Indonesia penuh. Tata letak, warna huruf, dan semua gambar sama seperti aslinya |
| `TV_BRACKET_TABLE_2026_Indo_asli.xlsx` | File asli (tidak diubah) |
| `produk_bracket.json` | Database lengkap: parameter terurai jadi angka (VESA, ukuran layar min/maks, beban, ukuran karton dalam cm), daftar gambar |
| `produk_bracket.csv` | Database yang sama dalam bentuk tabel (bisa dibuka di Excel) |
| `gambar/` | Gambar dari Excel, nama file: `<no>_<model>_<urutan>` |
| `build_database.py` | Skrip pembuat semua file di atas: `python3 -I build_database.py <file.xlsx> <folder output>` |

## Yang diterjemahkan / dirapikan
| Asli | Bahasa Indonesia |
|---|---|
| TV BRACKET | BRACKET TV |
| Picture | Gambar |
| Detailed Parameters | Parameter Detail |
| PCS/ctn · `20套/箱` | Isi/Karton · `20 set/karton` |
| out box size · `52.5*37*23.5cm` | Ukuran Karton · `52,5 × 37 × 23,5 cm` |
| N.W/CTN · G.W/CTN | Berat Bersih · Berat Kotor (per karton) |
| `VESA:200*200` | `VESA: 200 × 200 mm` |
| `Screen size:14-42` | `Ukuran layar: 14–42 inci` |
| `Tilt:±15°` | `Kemiringan (tilt): ±15°` |
| `MAX load:40kg` | `Beban maksimal: 40 kg` |

Satuan **mm** (VESA) dan **inci** (layar) ditambahkan karena itu satuan baku; di file asli tidak tertulis.
Satuan berat juga tidak tertulis, dianggap **kg**.

## Ringkasan produk
| Kategori | Model |
|---|---|
| Bracket dinding miring (tilt ±15°) — 13 | CF-1442, CF-2660, SB-1442, QB-1045, QB-3260, FB-1045, PH-1442, PH-2660, PX-1442, PX-2660, PX-1045, JP-1445, JP-2660 |
| Bracket dinding lengan ayun (full motion) — 4 | CFX-1450, CFX-1455, QBX-1045, QBX-3260 |
| Bracket dinding tetap (fixed, tanpa tilt) — 2 | TB-1042, TB-2060 |
| Stand TV beroda (trolley) — 4 | AVA1500-60-1P (32–80″, 45,5 kg), AV-1500 (32–65″), AV-1700 (32–70″), AV-1800 (42–100″, VESA 600 × 900) |

Kategori ditentukan dari gambar dan parameter; tidak tertulis di file asli.

## Merek
- **Tidak ada kolom merek dan harga di file asli.** Dari gambar kotak: QB-1045/QB-3260/QBX = **QUALITY**, PX-1442/PX-2660 = **POLAX**.
  Merek model lain (CF, CFX, SB, TB, FB, PH, JP, AV) belum diketahui.

## Jenis sama, beda merek
Model di bawah ini **jenis yang sama, hanya beda merek** (dikonfirmasi pengguna, 11 Des 2026).
Parameter, isi karton, ukuran karton, dan beratnya sama persis. Di database tercatat di kolom `jenis_sama_beda_merek`.

| Jenis | Model (merek berbeda) |
|---|---|
| Tilt, VESA 200 × 200, 14–42″, 40 kg | CF-1442 · QB-1045 (QUALITY) · PH-1442 · PX-1442 (POLAX) · JP-1445 |
| Tilt, VESA 400 × 400, 26–60″, 40 kg | CF-2660 · QB-3260 (QUALITY) · PH-2660 · PX-2660 (POLAX) · JP-2660 |
| Full motion, VESA 200 × 200, 14–50″, 30 kg | CFX-1450 · QBX-1045 (QUALITY) |
| Full motion, VESA 400 × 400, 14–55″, 30 kg | CFX-1455 · QBX-3260 (QUALITY) |
| Tilt, VESA 200 × 200, 14–42″, 30 kg | SB-1442 · FB-1045 · PX-1045 |

Karena jenisnya sama, wajar kalau beberapa model memakai foto produk yang sama.

## Catatan lain / perlu dikonfirmasi
- **Ukuran layar di kotak kemasan berbeda dengan tabel:** kotak QB-1045 tertulis **10–45″** (tabel: 14–42), kotak QB-3260 **32–60″** (tabel: 26–60).
- QBX-1045 dan QBX-3260 memakai satu gambar kotak yang sama (kotak itu memuat kedua tipe).
- Gambar QB-1045, QB-3260, QBX-1045, QBX-3260, PX-1442, PX-2660 adalah **gambar kotak kemasan**, bukan foto produk.
- Di file asli, beban maksimal **CFX-1450, CFX-1455 (30 kg)** dan **TB-2060 (35 kg)** ditulis **merah** (kemungkinan nilai yang diubah). Warna merah tetap dipertahankan di versi Indonesia.
- CFX-1450/CFX-1455 tertulis "Tilt ±15°" walaupun jenisnya lengan ayun; derajat putar (swivel) tidak tercantum.
