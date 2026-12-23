# Kasus Uji Aplikasi Pakar Kelinci

Gunakan kasus ini untuk menguji APK. Jawab gejala yang tercantum sesuai tingkat keyakinannya, jawab **Tidak tahu** untuk semua gejala lain, lalu bandingkan hasilnya dengan kolom 'Hasil yang diharapkan'.

**Asal angka:** hanya K1 yang angkanya tertulis di jurnal (Sajida dkk., 2024, hal. 104: Scabies 0,787008 = 78,70%). K2-K8 dihitung dengan rumus dan Tabel 4 jurnal yang sama, bukan angka yang tertulis di jurnal.

Rumus: CF(H,E) = CF(user) x CF(pakar); CF gabungan = CF lama + CF baru x (1 - CF lama). Skala jawaban (Tabel 3 jurnal): Pasti tidak -1,0; Hampir pasti tidak -0,8; Kemungkinan besar tidak -0,6; Mungkin tidak -0,4; Tidak tahu 0; Mungkin ya 0,4; Kemungkinan besar ya 0,6; Hampir pasti ya 0,8; Pasti ya 1,0.

## K1. Contoh hitungan jurnal (Sajida dkk., 2024, hal. 104)

Sumber angka: Dari jurnal

| Kode | Gejala yang dijawab | Jawaban |
|---|---|---|
| G01 | Nafsu makan hilang | Kemungkinan besar ya |
| G02 | Berat badan turun | Kemungkinan besar ya |
| G03 | Kulit kemerah-merahan | Kemungkinan besar ya |

**Hasil yang diharapkan:** Scabies 78.70% (Kemungkinan besar)

Urutan lengkap pada 'Semua Kemungkinan':

1. Scabies - 78.70%
2. Gastroenteritis - 66.72%
3. Radang Telinga - 66.72%
4. Radang Mata - 59.04%
5. Hipocalcium - 51.36%
6. Pneumonia - 51.36%

## K2. Gastroenteritis

Sumber angka: Dihitung

| Kode | Gejala yang dijawab | Jawaban |
|---|---|---|
| G12 | Muntah | Hampir pasti ya |
| G13 | Suhu tubuh tinggi | Kemungkinan besar ya |
| G11 | Diare | Mungkin ya |

**Hasil yang diharapkan:** Gastroenteritis 92.10% (Hampir pasti)

Urutan lengkap pada 'Semua Kemungkinan':

1. Gastroenteritis - 92.10%
2. Hipocalcium - 8.00%

## K3. Radang Telinga

Sumber angka: Dihitung

| Kode | Gejala yang dijawab | Jawaban |
|---|---|---|
| G14 | Menggaruk daun telinga | Hampir pasti ya |
| G16 | Gatal dan sakit pada telinga | Kemungkinan besar ya |
| G15 | Keluar cairan dalam lubang telinga | Mungkin ya |

**Hasil yang diharapkan:** Radang Telinga 92.10% (Hampir pasti)

Urutan lengkap pada 'Semua Kemungkinan':

1. Radang Telinga - 92.10%

## K4. Radang Mata

Sumber angka: Dihitung

| Kode | Gejala yang dijawab | Jawaban |
|---|---|---|
| G18 | Radang kelopak mata berwarna merah | Hampir pasti ya |
| G17 | Keluar cairan bernanah dari mata | Kemungkinan besar ya |
| G10 | Badan lemas | Mungkin ya |

**Hasil yang diharapkan:** Radang Mata 90.27% (Hampir pasti)

Urutan lengkap pada 'Semua Kemungkinan':

1. Radang Mata - 90.27%
2. Radang Telinga - 32.00%
3. Scabies - 24.00%
4. Pneumonia - 24.00%
5. Hipocalcium - 16.00%

## K5. Hipocalcium

Sumber angka: Dihitung

| Kode | Gejala yang dijawab | Jawaban |
|---|---|---|
| G19 | Tulang kaki lemah dan bengkok | Hampir pasti ya |
| G22 | Tidak kuat menahan berat badan | Hampir pasti ya |
| G21 | Kanibal | Kemungkinan besar ya |

**Hasil yang diharapkan:** Hipocalcium 91.71% (Hampir pasti)

Urutan lengkap pada 'Semua Kemungkinan':

1. Hipocalcium - 91.71%
2. Radang Mata - 16.00%

## K6. Pneumonia

Sumber angka: Dihitung

| Kode | Gejala yang dijawab | Jawaban |
|---|---|---|
| G24 | Sesak napas | Hampir pasti ya |
| G23 | Keluar cairan dalam hidung | Kemungkinan besar ya |
| G10 | Badan lemas | Mungkin ya |

**Hasil yang diharapkan:** Pneumonia 90.27% (Hampir pasti)

Urutan lengkap pada 'Semua Kemungkinan':

1. Pneumonia - 90.27%
2. Radang Telinga - 32.00%
3. Scabies - 24.00%
4. Radang Mata - 24.00%
5. Hipocalcium - 16.00%

## K7. Gejala berbobot 0 di jurnal (hanya G09 Area sekitar mata berwarna merah = Pasti ya)

Sumber angka: Dihitung

| Kode | Gejala yang dijawab | Jawaban |
|---|---|---|
| G09 | Area sekitar mata berwarna merah | Pasti ya |

**Hasil yang diharapkan:** muncul 'Tidak ada penyakit terdeteksi'.

## K8. Semua gejala dijawab 'Tidak tahu'

Sumber angka: Dihitung

**Hasil yang diharapkan:** muncul 'Tidak ada penyakit terdeteksi'.

## K9. Ada jawaban "tidak" (hasil dihitung, tidak ada di jurnal)

| Kode | Gejala | Jawaban |
|---|---|---|
| G01 | Nafsu makan hilang | Kemungkinan besar ya |
| G02 | Berat badan turun | Kemungkinan besar ya |
| G03 | Kulit kemerah-merahan | Pasti tidak |

Jawab **Tidak tahu** untuk gejala lain.

**Hasil yang diharapkan:** Scabies tidak muncul (CF akhirnya negatif). Yang muncul: Gastroenteritis 66.72%, Radang Telinga 66.72%, Radang Mata 59.04%, Hipocalcium 51.36%, Pneumonia 51.36%.

Hasil ini dihitung dengan rumus gabungan beda tanda: (CF lama + CF baru) / (1 - nilai terkecil dari |CF lama| dan |CF baru|). Jurnal Sajida hanya memberi contoh untuk jawaban positif.

## Catatan
- Hasil yang sama diperoleh ulang lewat perhitungan manual: kalikan CF pakar dari Tabel 4 dengan nilai jawaban, lalu gabungkan satu per satu. Tampilan 'Lihat Rincian Perhitungan CF' di aplikasi menunjukkan langkahnya.
- Pada K5, jawaban 'Hampir pasti' pada G19 dan G22 (CF pakar 0,8 keduanya) menghasilkan nilai gabungan tinggi karena rumus hanya menambah nilai.
- Tambahkan kolom 'Hasil di aplikasi' dan 'Sesuai/Tidak' saat Anda mengujinya, lalu jadikan tabel pengujian di laporan.
