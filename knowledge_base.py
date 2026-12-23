"""Basis pengetahuan: gejala, penyakit, dan nilai CF pakar.

SEMUA nilai CF pakar, daftar penyakit, dan daftar gejala diambil dari satu jurnal:

    Sajida, M., Yuhandri, Y., & Nurcahyo, G. W. (2024). Perancangan Sistem Pakar
    Dengan Metode Forward Chaining dan Certainty Factor Untuk Mendeteksi Penyakit
    Kelinci. Jurnal KomtekInfo, 11(3), 98-105. doi:10.35134/komtekinfo.v11i3.546

    - Daftar penyakit        : Tabel 1 (hal. 103)
    - Daftar gejala          : Tabel 2 (hal. 103)
    - Skala keyakinan (CF)   : Tabel 3 (hal. 103)
    - CF pakar gejala-penyakit: Tabel 4 (hal. 104)
      Pakar: Drh. Idham Fahmi, UPTD Rumah Sakit Hewan Sumatera Barat.

Nilai CF tidak boleh diubah tanpa sumber jurnal. Lihat SUMBER_NILAI_CF.md.
"""

SUMBER_UTAMA = ("Sajida, M., Yuhandri, Y., & Nurcahyo, G. W. (2024). Perancangan "
                "Sistem Pakar Dengan Metode Forward Chaining dan Certainty Factor "
                "Untuk Mendeteksi Penyakit Kelinci. Jurnal KomtekInfo, 11(3), 98-105.")
SUMBER_CF = "Sajida dkk. (2024), Tabel 4, hal. 104"

# Tabel 2 (hal. 103)
GEJALA = {
    "G01": "Nafsu makan hilang",
    "G02": "Berat badan turun",
    "G03": "Kulit kemerah-merahan",
    "G04": "Badan penuh koreng",
    "G05": "Bulu rontok",
    "G06": "Gatal-gatal pada tubuh",
    "G07": "Sulit hamil / keguguran",
    "G08": "Kulit telinga kemerah-merahan",
    "G09": "Area sekitar mata berwarna merah",
    "G10": "Badan lemas",
    "G11": "Diare",
    "G12": "Muntah",
    "G13": "Suhu tubuh tinggi",
    "G14": "Menggaruk daun telinga",
    "G15": "Keluar cairan dalam lubang telinga",
    "G16": "Gatal dan sakit pada telinga",
    "G17": "Keluar cairan bernanah dari mata",
    "G18": "Radang kelopak mata berwarna merah",
    "G19": "Tulang kaki lemah dan bengkok",
    "G20": "Suka makan bulu",
    "G21": "Kanibal",
    "G22": "Tidak kuat menahan berat badan",
    "G23": "Keluar cairan dalam hidung",
    "G24": "Sesak napas",
}

# Teks default bila jurnal sumber tidak memuat deskripsi/penanganan penyakit.
_BELUM_ADA_DESKRIPSI = ("Jurnal sumber belum memuat uraian untuk penyakit ini.")
_BELUM_ADA_SOLUSI = ("Jurnal sumber belum memuat penanganan untuk penyakit ini. "
                     "Segera konsultasikan ke dokter hewan.")

# Tabel 1 (hal. 103) dan Tabel 4 (hal. 104).
# Deskripsi/penanganan hanya diisi bila ada di jurnal yang Anda berikan
# (Sari dkk., 2022, MEANS 7(2), hal. 217-218, Tabel 2). Selain itu diberi teks default.
PENYAKIT = {
    "P01": {
        "nama": "Scabies",
        "deskripsi": "Kudis akibat kutu mikroskopik yang bersarang di bawah lapisan "
                     "kulit sehingga menimbulkan gatal. (Sari dkk., 2022, hal. 217)",
        "solusi": "Pemberian obat antibiotik (suntik atau minum) oleh dokter hewan, "
                  "jaga kebersihan kandang, dan isolasi kelinci yang terserang agar "
                  "tidak menular. (Sari dkk., 2022, Tabel 2, hal. 218)",
        "gejala": {
            "G01": 0.6, "G02": 0.6, "G03": 0.8, "G04": 0.8, "G05": 0.8,
            "G06": 1.0, "G07": 0.2, "G08": 0.6, "G09": 0.0, "G10": 0.6,
        },
    },
    "P02": {
        "nama": "Gastroenteritis",
        "deskripsi": _BELUM_ADA_DESKRIPSI,
        "solusi": _BELUM_ADA_SOLUSI,
        "gejala": {"G01": 0.8, "G02": 0.6, "G11": 0.6, "G12": 1.0, "G13": 0.8},
    },
    "P03": {
        "nama": "Radang Telinga",
        "deskripsi": _BELUM_ADA_DESKRIPSI,
        "solusi": _BELUM_ADA_SOLUSI,
        "gejala": {
            "G01": 0.8, "G02": 0.6, "G08": 0.4, "G05": 0.6, "G14": 1.0,
            "G15": 0.6, "G16": 0.8, "G10": 0.8,
        },
    },
    "P04": {
        "nama": "Radang Mata",
        "deskripsi": "Mata mengeluarkan cairan dan tampak radang kemerahan, "
                     "terutama pada kelopak atau selaput mata. (Sari dkk., 2022, hal. 217-218)",
        "solusi": "Pengobatan memakai obat tetes atau salep mata yang mengandung "
                  "antibiotik, sesuai petunjuk dokter hewan. "
                  "(Sari dkk., 2022, Tabel 2, hal. 218)",
        "gejala": {
            "G01": 0.6, "G02": 0.6, "G17": 0.6, "G18": 1.0, "G22": 0.2, "G10": 0.6,
        },
    },
    "P05": {
        "nama": "Hipocalcium",
        "deskripsi": _BELUM_ADA_DESKRIPSI,
        "solusi": _BELUM_ADA_SOLUSI,
        "gejala": {
            "G01": 0.4, "G02": 0.6, "G05": 0.4, "G20": 0.4, "G21": 0.6,
            "G07": 0.8, "G19": 0.8, "G22": 0.8, "G11": 0.2, "G10": 0.4,
        },
    },
    "P06": {
        "nama": "Pneumonia",
        "deskripsi": "Radang paru-paru yang disebabkan bakteri Pasteurella dan dapat "
                     "menular. (Sari dkk., 2022, hal. 217)",
        "solusi": "Pemberian antibiotik dan perawatan oleh dokter hewan. "
                  "(Sari dkk., 2022, Tabel 2, hal. 218)",
        "gejala": {"G01": 0.4, "G02": 0.6, "G24": 1.0, "G23": 0.6, "G10": 0.6},
    },
}

# Skala keyakinan pengguna: istilah dan nilai mengikuti Tabel 3 Sajida dkk.
# (2024), hal. 103.
# - "Pasti tidak": Tabel 3 tertulis -0.1, padahal teks di bawahnya menyebut
#   skala -1 sampai 1 dan Burhani dkk. (2014), Tabel 1 hal. 2 menulis -1.0.
#   Jadi dipakai -1.0.
# - "Tidak tahu": Tabel 3 berupa rentang -0.2 sampai 0.2. Dipakai 0.0
#   (di dalam rentang, tidak menambah dan tidak mengurangi keyakinan).
PILIHAN_USER = [
    ("Pasti tidak", -1.0),
    ("Hampir pasti tidak", -0.8),
    ("Kemungkinan besar tidak", -0.6),
    ("Mungkin tidak", -0.4),
    ("Tidak tahu", 0.0),
    ("Mungkin ya", 0.4),
    ("Kemungkinan besar ya", 0.6),
    ("Hampir pasti ya", 0.8),
    ("Pasti ya", 1.0),
]
