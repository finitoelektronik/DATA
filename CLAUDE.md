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

### Antena (`data/antena/TV_ANTENNA_TABLE.xlsx`)
- Merek: FINITO dan ELSTON. Kategori: Yagi outdoor, panel indoor dua pita (VHF+UHF), panel indoor pasif, dll.
- Contoh dari tabel (dari screenshot sesi "Data antena"): ELSTON EL-77B / EL-77D / FAD-888LM 11–14 dBi UHF; FAD-N880 25–30 dBi UHF; FAD-S950 (booster) 22–28 dBi; FAD-750-2 ("UFO", tiang) 16–20 dBi, 470–806 MHz;
  FAD-600/600Z/ID300 12–18 / 22–28 dBi, 174–230 & 470–860 MHz; FAD-25L / ELSTON-C600 0–5 dBi (pasif).
- **Perhatian:** di Excel, posisi gambar pada baris 14–22 bergeser dari modelnya. Cocokkan foto dengan model secara manual.
- Katalog/PDF antena di `dokumen/antena/` dibuat sebelum Excel ini tersedia; ganti datanya dengan Excel.
- Versi Bahasa Indonesia: `dokumen/antena/Tabel_Parameter_Antena_TV_ID.xlsx`. Gambar PNG di Excel asli punya latar transparan: tempel di atas latar putih saat diekstrak, kalau tidak latarnya jadi hitam.
- Pasangan foto: EL-101-2/F18C-2 = panel + adaptor listrik; EL-101-1/F16C = panel + kabel booster inline; Elston = motif piramida, Finito = motif garis V. FAD-S950 = Yagi dengan reflektor jaring (biru); FAD-N880 = Yagi panjang dengan booster di tiang.

### Rice cooker RC-002
- Nama unit: Penanak Nasi Listrik Multi Fungsi. Panci dalam menyatu (tidak bisa dilepas).
- Brosur lipat 1 lembar (ID) adalah versi yang disetujui; versi EN untuk pabrik China.
