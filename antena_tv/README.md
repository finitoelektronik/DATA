# Database Antena TV 2026

Sumber: `TV ANTENNA TABLE 2026 Indo .xlsx` (23 produk merek Finito & Elston, 33 gambar).

| File | Isi |
|---|---|
| `Tabel_Antena_TV_2026_ID.xlsx` | Versi bahasa Indonesia penuh. Tata letak dan semua gambar sama seperti aslinya |
| `TV_ANTENNA_TABLE_2026_Indo_asli.xlsx` | File asli |
| `produk_antena.json` | Database lengkap: parameter terurai, ukuran dalam angka (cm), daftar gambar |
| `produk_antena.csv` | Database yang sama dalam bentuk tabel (bisa dibuka di Excel) |
| `gambar/` | Gambar produk, nama file: `<no>_<model>_<urutan>` |

## Yang diterjemahkan / dirapikan
- `20套/箱` → `20 set/karton` (semua jumlah isi karton)
- Ukuran `41.5*10.5*6.5cm` → `41,5 × 10,5 × 6,5 cm` (koma desimal, satuan cm ditambahkan bila belum ada)
- `/` (tidak ada data) → `–`
- "Ukuran Kotak Warna" → "Ukuran Kotak Kemasan (Color Box)"
- 01-HD: `10 A 250 V AC / 880 W` → `Arus/tegangan: 10 A, 250 V AC; Daya listrik: 880 W`

## Ringkasan produk
- Antena luar ruangan (Yagi): ELSTON EL-77B, EL-77D, FAD-888LM, FAD-750-2
- Antena luar ruangan + booster: FAD-S950, FAD-N880
- Antena dalam ruangan (panel): FAD-600, FAD-600Z, FAD-ID300, FAD-25L, FAD-25L PRO, ELSTON-C600, C600 Pro, EL-101-1, EL-101-2, Finito F18C-2 ADK-01, Finito F16C
- Antena dalam ruangan lain: FAD AIR PRO 01 (tongkat), ELSTON ES-40 (tipis), ES-40M (booster USB)
- Bukan antena: F-4250 (radio AM/FM/SW), 01-HD (pengering rambut), FNT-HC4 (catokan rambut)

## Catatan
- FAD-888LM belum punya data isi karton, ukuran karton luar, dan berat.
- 01-HD belum punya ukuran kotak kemasan; ES-40 dan ES-40M ditulis `/` di file asli.
- Kategori di database ditentukan dari gambar dan parameter, tidak tertulis di file asli.
- Gambar booster/remote untuk FAD-S950 dan FAD-N880 di file asli saling tumpang tindih antar baris, jadi bisa tertukar.
