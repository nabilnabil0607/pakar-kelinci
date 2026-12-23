# Daftar Sumber Nilai Certainty Factor - Pakar Kelinci

Semua penyakit, gejala, dan nilai CF pakar pada aplikasi berasal dari satu jurnal. Tidak ada nilai yang ditebak atau dibuat oleh AI.

## Sumber utama

- **Penulis**: Mayang Sajida, Y. Yuhandri, Gunadi Widi Nurcahyo
- **Tahun**: 2024
- **Judul**: Perancangan Sistem Pakar Dengan Metode Forward Chaining dan Certainty Factor Untuk Mendeteksi Penyakit Kelinci
- **Jurnal**: Jurnal KomtekInfo, Vol. 11 No. 3, hal. 98-105. doi: 10.35134/komtekinfo.v11i3.546
- **Pakar**: Drh. Idham Fahmi, UPTD Rumah Sakit Hewan Sumatera Barat
- **Bagian yang dipakai**: Tabel 1 (penyakit, hal. 103), Tabel 2 (gejala, hal. 103), Tabel 3 (skala keyakinan, hal. 103), Tabel 4 (CF pakar, hal. 104), contoh perhitungan (hal. 104)

## Sumber pendukung

- **Uraian dan penanganan** Scabies, Radang Mata, dan Pneumonia: Lidiya Okta Sari, Lena Elfianty, Rizka Tri Alinse (2022). *Sistem Pakar Diagnosa Penyakit Pada Kelinci Anggora Menggunakan Metode Certainty Factor.* MEANS (Media Informasi Analisa dan Sistem), 7(2), hal. 215-221. Uraian: hal. 217-218; penanganan: Tabel 2, hal. 218.
- **Rumus gabungan untuk CF negatif**: Burhani dkk. (2014), hal. 2 (kedua CF positif dan kedua CF negatif). Untuk tanda berbeda dipakai rumus standar metode Certainty Factor: (CF lama + CF baru) / (1 - nilai terkecil dari |CF lama| dan |CF baru|). Jurnal Sajida hanya memberi rumus untuk CF positif.

## Skala keyakinan pengguna (Sajida dkk., 2024, Tabel 3, hal. 103)

| Istilah | Nilai CF |
|---|---|
| Pasti tidak | -1.0 |
| Hampir pasti tidak | -0.8 |
| Kemungkinan besar tidak | -0.6 |
| Mungkin tidak | -0.4 |
| Tidak tahu | 0 |
| Mungkin ya | 0.4 |
| Kemungkinan besar ya | 0.6 |
| Hampir pasti ya | 0.8 |
| Pasti ya | 1.0 |

Dua hal berbeda dari tulisan Tabel 3:
- "Pasti tidak" di Tabel 3 tertulis -0.1. Teks tepat di bawah tabel menyebut skala -1 sampai 1, dan Burhani dkk. (2014), Tabel 1 hal. 2 menulis -1.0. Jadi dipakai -1.0.
- "Tidak tahu" di Tabel 3 berupa rentang -0.2 sampai 0.2. Dipakai 0 (di dalam rentang).

## Nilai CF pakar tiap gejala (Sajida dkk., 2024, Tabel 4, hal. 104)

### P01 - Scabies

| Kode gejala | Gejala | CF pakar | Sumber |
|---|---|---|---|
| G01 | Nafsu makan hilang | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G02 | Berat badan turun | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G03 | Kulit kemerah-merahan | 0,8 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G04 | Badan penuh koreng | 0,8 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G05 | Bulu rontok | 0,8 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G06 | Gatal-gatal pada tubuh | 1,0 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G07 | Sulit hamil / keguguran | 0,2 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G08 | Kulit telinga kemerah-merahan | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G09 | Area sekitar mata berwarna merah | 0,0 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G10 | Badan lemas | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |

### P02 - Gastroenteritis

| Kode gejala | Gejala | CF pakar | Sumber |
|---|---|---|---|
| G01 | Nafsu makan hilang | 0,8 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G02 | Berat badan turun | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G11 | Diare | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G12 | Muntah | 1,0 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G13 | Suhu tubuh tinggi | 0,8 | Sajida dkk. (2024), Tabel 4, hal. 104 |

### P03 - Radang Telinga

| Kode gejala | Gejala | CF pakar | Sumber |
|---|---|---|---|
| G01 | Nafsu makan hilang | 0,8 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G02 | Berat badan turun | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G08 | Kulit telinga kemerah-merahan | 0,4 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G05 | Bulu rontok | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G14 | Menggaruk daun telinga | 1,0 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G15 | Keluar cairan dalam lubang telinga | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G16 | Gatal dan sakit pada telinga | 0,8 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G10 | Badan lemas | 0,8 | Sajida dkk. (2024), Tabel 4, hal. 104 |

### P04 - Radang Mata

| Kode gejala | Gejala | CF pakar | Sumber |
|---|---|---|---|
| G01 | Nafsu makan hilang | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G02 | Berat badan turun | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G17 | Keluar cairan bernanah dari mata | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G18 | Radang kelopak mata berwarna merah | 1,0 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G22 | Tidak kuat menahan berat badan | 0,2 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G10 | Badan lemas | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |

### P05 - Hipocalcium

| Kode gejala | Gejala | CF pakar | Sumber |
|---|---|---|---|
| G01 | Nafsu makan hilang | 0,4 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G02 | Berat badan turun | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G05 | Bulu rontok | 0,4 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G20 | Suka makan bulu | 0,4 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G21 | Kanibal | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G07 | Sulit hamil / keguguran | 0,8 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G19 | Tulang kaki lemah dan bengkok | 0,8 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G22 | Tidak kuat menahan berat badan | 0,8 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G11 | Diare | 0,2 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G10 | Badan lemas | 0,4 | Sajida dkk. (2024), Tabel 4, hal. 104 |

### P06 - Pneumonia

| Kode gejala | Gejala | CF pakar | Sumber |
|---|---|---|---|
| G01 | Nafsu makan hilang | 0,4 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G02 | Berat badan turun | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G24 | Sesak napas | 1,0 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G23 | Keluar cairan dalam hidung | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |
| G10 | Badan lemas | 0,6 | Sajida dkk. (2024), Tabel 4, hal. 104 |

## Rumus (Sajida dkk., 2024, hal. 104)

- CF(H,E) = CF(user) x CF(pakar)
- CF gabungan = CF lama + CF baru x (1 - CF lama)

## Hasil pemeriksaan

- Seluruh nilai pada Tabel 4 sudah dicocokkan ulang dengan tabel di jurnal (6 penyakit, 24 gejala).
- Contoh hitungan jurnal (hal. 104): gejala G01, G02, G03 dijawab 'Kemungkinan besar' (0,6) menghasilkan Scabies 0,787008 = 78,70%. Aplikasi menghasilkan angka yang sama.

## Hal yang perlu diketahui

1. Jurnal menulis CF(G03) = 0,6 x 0,8 = 0,36 pada contohnya. Seharusnya 0,48, dan perhitungan berikutnya memang memakai 0,48. Itu salah ketik di jurnal; hasil akhirnya benar.
2. Pada Scabies, gejala G09 (Area sekitar mata berwarna merah) bernilai 0 di Tabel 4. Nilai itu dipertahankan sesuai jurnal, sehingga G09 tidak mempengaruhi hasil.
3. Jurnal tidak memuat uraian dan penanganan untuk Gastroenteritis, Radang Telinga, dan Hipocalcium. Aplikasi menampilkan teks netral dan saran ke dokter hewan, bukan tulisan karangan.
4. Untuk Pneumonia, Sari dkk. (2022) juga menyarankan kandang dengan aliran angin langsung. Saran itu tidak dipakai karena meragukan; hanya bagian antibiotik yang dikutip.
5. Jurnal 1 (Burhani, 2014) tidak memuat tabel CF lengkap. Jurnal 4 (Aritonang, 2023) tabelnya tidak konsisten (nama gejala tidak cocok dengan kodenya dan contohnya menyebut domba), sehingga keduanya tidak dipakai sebagai sumber nilai.
6. Karena rumus gabungan hanya menambah nilai, jika banyak gejala dijawab 'Pasti' hasilnya mendekati 100% untuk beberapa penyakit. Ini sifat rumus pada jurnal.
