# Katalog Produk FINITO · ELSTON 2026

`Katalog_Produk_Finito_Elston_2026.pdf` — A4, 10 halaman, **tanpa harga dan tanpa program promo** (skema Harga Mitra CAP tidak dimasukkan).

| Bagian | Isi |
|---|---|
| Antena TV luar ruangan | FAD-888LM, FAD-N880, FAD-S950, FAD-750-2 (Finito) · EL-77B, EL-77D (Elston) |
| Antena TV dalam ruangan — panel | FAD-600, FAD-600Z, FAD-ID300, FAD-25L, FAD-25L PRO, F18C-2 / ADK-01, F16C (Finito) · C600, C600 Pro, EL-101-1, EL-101-2 (Elston) |
| Antena tipis & mini | FAD AIR PRO 01 (Finito) · ES-40, ES-40M (Elston) |
| Bracket TV | TB-1042, TB-2060, SB-1442, CF-1442, CF-2660, CFX-1450, CFX-1455 (Finito) |
| Elektronik rumah tangga | RC-002 penanak nasi, F-4250 radio, 01-HD hair dryer, FNT-HC4 catok (Finito) |
| Tabel ringkas | Spesifikasi utama + data kemasan semua model |

Total 31 model: 23 Finito, 8 Elston.

## Sumber data
- `antena_tv/produk_antena.json` (Excel pabrik TV ANTENNA TABLE 2026 Indo) — antena, radio, hair dryer, catok
- `data/antena/foto/` — foto antena latar putih + foto kelengkapan (pemetaan foto dicek manual)
- `bracket_tv/produk_bracket.json` (Excel pabrik TV BRACKET TABLE 2026 Indo) — hanya merek Finito
- RC-002: spesifikasi dari brosur RC-002 (220 V, 500 W, 50 Hz; fungsi masak nasi, bubur, hot pot, jaga hangat). Data kemasan karton belum ada.

## Membuat ulang
```bash
NODE_PATH=$(npm root -g) python3 -I katalog/sumber/buat_katalog.py
```
Butuh Python (Pillow) dan Node + Playwright (Chromium).

## Catatan
- Data FAD-888LM (isi/karton, ukuran karton, berat) dan kotak kemasan ES-40/ES-40M, 01-HD belum ada dari pabrik → ditulis “–”.
- Jenis antena (Yagi, panel, dll.) ditentukan dari foto dan parameter, tidak tertulis di Excel.
