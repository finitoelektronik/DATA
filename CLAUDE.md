# Peraturan Kerja untuk Repo DATA

Peraturan ini berlaku untuk **semua perintah** yang dikerjakan di repo ini.

## 1. Utamakan data yang sudah pernah diberikan

- Sebelum mengerjakan perintah apa pun, **periksa dulu file data yang ada di repo ini**
  (misalnya `Harga_Mitra_CAP.pptx` dan file lain yang ditambahkan kemudian).
- Jawaban, perhitungan, laporan, presentasi, dan dokumen **wajib bersumber dari data di repo ini**
  dan dari data yang pernah diberikan pengguna dalam percakapan.
- Jangan mengarang angka, harga, nama mitra, atau informasi lain yang tidak ada di data.

## 2. Jika data tidak tersedia

- Jika data yang dibutuhkan tidak ada di repo, **sampaikan dengan jelas** bahwa data tersebut belum tersedia,
  lalu minta pengguna untuk melengkapinya.
- Sumber luar (internet, asumsi umum) hanya boleh dipakai jika pengguna mengizinkan,
  dan harus **ditandai jelas** sebagai data dari luar, terpisah dari data repo.

## 3. Sebutkan sumber data

- Setiap hasil kerja menyebutkan file mana yang dipakai sebagai sumber
  (contoh: "Sumber: `Harga_Mitra_CAP.pptx`, slide 3").

## 4. Konsistensi dan pembaruan data

- Jika ada beberapa versi data yang berbeda, gunakan versi **terbaru** dan beri tahu pengguna tentang perbedaannya.
- Data baru yang diberikan pengguna sebaiknya disimpan ke repo ini agar bisa dipakai lagi untuk perintah berikutnya.

## 5. Bahasa

- Gunakan Bahasa Indonesia dalam jawaban, kecuali pengguna meminta bahasa lain.

## 6. Penyimpanan data

- Struktur repo dan indeks semua file ada di `README.md`. **Perbarui indeks itu setiap kali menambah file.**
- File asli dari pengguna disimpan di `data/<topik>/` tanpa diubah. Hasil kerja disimpan di `dokumen/<topik>/`.
- File yang diupload di chat hanya ada di container sesi itu. **Segera simpan ke repo, commit, dan push**,
  supaya bisa dipakai di sesi lain.

## 7. Pembelajaran dari data (catatan untuk sesi berikutnya)

### Harga (`data/harga/Harga_Mitra_CAP.pptx`)
- Harga Anda = Harga MD dikurangi potongan. Tempo 90 hari = Harga MD; 60 hari -1%; 30 hari -2%; tunai saat tiba -3%.
- Deposit: Rp 50 jt -4%, Rp 100 jt -5%, Rp 150 jt -6%, Rp 200 jt -7%, dihitung dari **sisa saldo** saat order dikonfirmasi.
- Bonus akhir tahun (> Rp 1 M / 3 M / 5 M): persentase **belum ditetapkan** (tertulis "___ %").
- Harga sama untuk semua toko; deposit tidak bisa ditarik tunai; tempo perlu persetujuan SINOSURE.
- Harga MD per produk **belum ada** di repo.

### Antena (`data/antena/TV_ANTENNA_TABLE_2026.xlsx` → `data/antena/antena.csv`)
- Excel berisi 23 baris: **20 antena** (12 FINITO, 8 ELSTON) + 3 produk lain (radio F-4250, hair dryer 01-HD, catok FNT-HC4).
- Semua antena: impedansi 75 Ω. Gain & frekuensi per model ada di `antena.csv`.
- Kategori (disusun dari parameter + foto, tidak tertulis di Excel):
  Yagi outdoor (EL-77B, EL-77D, FAD-888LM, 11–14 dBi) · Outdoor "UFO" FAD-750-2 (16–20 dBi, 470–806 MHz) ·
  Outdoor dengan rotor (FAD-S950 22–28 dBi, FAD-N880 25–30 dBi) · Panel dua pita VHF+UHF (FAD-600/600Z/ID300) ·
  Panel aktif gain tinggi 22–28 dBi (FAD-25L PRO, C600 Pro, EL-101-2, F18C-2 ADK-01, EL-101-1, F16C) ·
  Panel pasif 0–5 dBi (FAD-25L, ELSTON-C600) · Antena tipis (ES-40, ES-40M) · Antena mini (FAD AIR PRO 01).
- Data yang kurang di Excel: FAD-888LM tanpa isi/karton, ukuran karton dan berat; ES-40/ES-40M tanpa ukuran color box;
  satuan berat tidak tertulis (dianggap kg); nomor urut baris 22–25 semuanya tertulis 20.
- Posisi gambar di Excel baris 14–22 tumpang tindih; pemetaan foto ke model sudah dicek manual di `ekstrak_excel.py` (PETA).
- Foto FAD-750-2 memakai logo Elston, padahal nama modelnya FAD (FINITO). Perlu dikonfirmasi.
- **Jangan pakai data Tokopedia** untuk antena: isinya berbeda dengan Excel pabrik (misalnya FAD-600 adalah panel, bukan yagi di tiang).
- Harga MD per model **belum ada**.

### Rice cooker RC-002
- Nama unit: Penanak Nasi Listrik Multi Fungsi. Panci dalam menyatu (tidak bisa dilepas).
- Brosur lipat 1 lembar (ID) adalah versi yang disetujui; versi EN untuk pabrik China.
