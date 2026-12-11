# Repo DATA — Finito Elektronik

Tempat semua data dan dokumen yang pernah dikirim pengguna. **Aturan kerja ada di [`CLAUDE.md`](CLAUDE.md).**

## Struktur folder

| Folder | Isi |
|---|---|
| `data/` | **Data sumber** (file asli dari pengguna). Jangan diubah; tambahkan versi baru jika ada pembaruan. |
| `dokumen/` | **Hasil kerja** (PDF, Word, brosur) yang dibuat dari data di `data/`. |

## Indeks data sumber (`data/`)

| File | Isi | Diterima |
|---|---|---|
| `data/harga/Harga_Mitra_CAP.pptx` | Skema Harga Mitra CAP (FINITO · ELSTON · GOTAMA): potongan tempo/tunai 0–3%, deposit 4–7% dari sisa saldo, simulasi harga, bonus akhir tahun (persen belum diisi), aturan SINOSURE | 25 Nov 2026 |
| `data/antena/TV_ANTENNA_TABLE_2026.xlsx` | **File asli** dari pabrik China (34 MB): 23 baris produk dengan foto, model, parameter, ukuran color box, isi per karton (套/箱 = set/karton), ukuran karton, N.W/G.W | 11 Des 2026 |
| `data/antena/antena.csv` | Data Excel yang sudah dirapikan, satu baris per produk: merek, kategori, gain, frekuensi, impedansi, VSWR, kemasan, volume karton (m³), path foto, catatan. **Pakai file ini untuk pekerjaan berikutnya.** | dibuat 11 Des 2026 |
| `data/antena/foto/` | Foto produk dari Excel (latar putih, maks. 1400 px), nama file = kode model. Foto aksesori (adaptor, remote, booster) di `foto/aksesori/`. | dibuat 11 Des 2026 |

## Indeks dokumen (`dokumen/`)

| Folder | Isi | Status |
|---|---|---|
| `dokumen/antena/` | `Katalog_Antena_Finito.pdf` (katalog 20 antena dengan foto, 12 hal.), `Data_Antena_Finito.pdf` (tabel lengkap, landscape) | Final, dari Excel pabrik + pptx. Harga MD per model belum ada. |
| `dokumen/antena/sumber/` | `ekstrak_excel.py` (Excel → CSV + foto), `buat_katalog.py` (CSV → kedua PDF). Jalankan dari root repo. | Sumber |
| `dokumen/rice-cooker-RC-002/` | `Brosur_Finito_RC-002.pdf` (ID, versi disetujui), `Manual_Finito_RC-002_EN.pdf` (EN, untuk pabrik) | Final |
| `dokumen/rice-cooker-RC-002/sumber/` | HTML brosur ID & EN, foto produk, logo Finito, `build.js` (render ke PDF dengan Playwright: `node build.js brosur.html ../Brosur_Finito_RC-002.pdf`) | Sumber |
| `dokumen/legalitas-OSS/` | Dokumen pemenuhan persyaratan OSS: 1a kapasitas & bahan baku KBLI 27510 (mixer), 1b KBLI 27520 (setrika/oven), 2 spesifikasi mesin, 3 struktur organisasi, 4 bagan alur proses, 5 surat pernyataan tidak memproduksi alkes. PDF + versi Word di `Word/`. | Final |

## Asal branch

Data ini digabung pada 11 Des 2026 dari branch-branch sesi sebelumnya:
`beautiful-noether` (pptx), `funny-lovelace` (OSS), `tender-thompson` (sumber brosur RC-002),
`blissful-maxwell` / `zen-babbage` (PDF RC-002, identik), `wizardly-heisenberg` (CLAUDE.md).
Draf manual RC-002 lama (A5) yang dinyatakan keliru **tidak** disertakan.
