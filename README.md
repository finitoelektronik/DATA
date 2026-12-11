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
| `data/antena/TV_ANTENNA_TABLE.xlsx` | **Belum tersimpan.** Tabel parameter antena dari pabrik China: 23 baris produk dengan foto, model, gain, frekuensi, ukuran kemasan, isi per karton, N.W/G.W. Masih ada di sesi "Data antena" (sekitar 34 MB). | 11 Des 2026 |

## Indeks dokumen (`dokumen/`)

| Folder | Isi | Status |
|---|---|---|
| `dokumen/antena/Tabel_Parameter_Antena_TV_ID.xlsx` | Terjemahan Bahasa Indonesia dari `TV_ANTENNA_TABLE.xlsx` (23 baris, plus kolom Merek dan sheet Catatan). Data diambil dari isi Excel yang dibaca di sesi "Data antena". Kolom Gambar masih kosong. | Siap pakai; foto menyusul setelah Excel asli tersimpan |
| `dokumen/antena/` | `Data_Antena_Finito.pdf`, `Katalog_Antena_Finito.pdf` | **Sementara.** Daftar model diambil dari listing Tokopedia (data luar), bukan dari Excel pabrik. Perlu dibuat ulang setelah Excel tersimpan. |
| `dokumen/rice-cooker-RC-002/` | `Brosur_Finito_RC-002.pdf` (ID, versi disetujui), `Manual_Finito_RC-002_EN.pdf` (EN, untuk pabrik) | Final |
| `dokumen/rice-cooker-RC-002/sumber/` | HTML brosur ID & EN, foto produk, logo Finito, `build.js` (render ke PDF dengan Playwright: `node build.js brosur.html ../Brosur_Finito_RC-002.pdf`) | Sumber |
| `dokumen/legalitas-OSS/` | Dokumen pemenuhan persyaratan OSS: 1a kapasitas & bahan baku KBLI 27510 (mixer), 1b KBLI 27520 (setrika/oven), 2 spesifikasi mesin, 3 struktur organisasi, 4 bagan alur proses, 5 surat pernyataan tidak memproduksi alkes. PDF + versi Word di `Word/`. | Final |

## Asal branch

Data ini digabung pada 11 Des 2026 dari branch-branch sesi sebelumnya:
`beautiful-noether` (pptx), `funny-lovelace` (OSS), `tender-thompson` (sumber brosur RC-002),
`blissful-maxwell` / `zen-babbage` (PDF RC-002, identik), `wizardly-heisenberg` (CLAUDE.md).
Draf manual RC-002 lama (A5) yang dinyatakan keliru **tidak** disertakan.
