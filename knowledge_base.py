"""Basis pengetahuan: gejala, penyakit, dan nilai CF pakar."""

GEJALA = {
    "G01": "Kelinci sering menggaruk badan / gatal berlebihan",
    "G02": "Bulu rontok",
    "G03": "Kulit bersisik atau berkerak",
    "G04": "Kerak tebal kecokelatan di dalam telinga",
    "G05": "Sering menggoyangkan kepala / menggaruk telinga",
    "G06": "Bersin-bersin",
    "G07": "Keluar lendir kental dari hidung",
    "G08": "Mata berair / belekan",
    "G09": "Nafsu makan menurun",
    "G10": "Diare",
    "G11": "Feses berlendir atau berdarah",
    "G12": "Perut kembung / mengeras",
    "G13": "Lesu dan lemas",
    "G14": "Berat badan menurun",
    "G15": "Luka / kemerahan di telapak kaki",
    "G16": "Pincang atau enggan bergerak",
    "G17": "Bercak botak berbentuk bulat",
    "G18": "Kelopak mata / wajah / telinga membengkak",
    "G19": "Sulit bernapas / napas berbunyi",
    "G20": "Tidak buang kotoran > 12 jam",
    "G21": "Kepala miring",
    "G22": "Bulu kaki depan kusut dan basah (sering mengusap hidung)",
}

# CF pakar (0..1) per gejala untuk setiap penyakit
PENYAKIT = {
    "P01": {
        "nama": "Scabies (Kudis)",
        "deskripsi": "Infeksi tungau Sarcoptes scabiei yang menyerang kulit, "
                     "biasanya di sekitar hidung, mulut, dan kaki.",
        "solusi": "Isolasi kelinci, bersihkan kandang, dan konsultasikan ke dokter "
                  "hewan untuk obat anti-tungau (mis. ivermectin).",
        "gejala": {"G01": 0.8, "G02": 0.7, "G03": 0.8, "G09": 0.3, "G13": 0.2},
    },
    "P02": {
        "nama": "Kutu Telinga (Ear Mites)",
        "deskripsi": "Infestasi tungau Psoroptes cuniculi di saluran telinga.",
        "solusi": "Jangan mencongkel kerak. Bawa ke dokter hewan untuk obat tetes "
                  "telinga/anti-parasit dan bersihkan kandang.",
        "gejala": {"G04": 0.9, "G05": 0.8, "G01": 0.5, "G21": 0.4},
    },
    "P03": {
        "nama": "Snuffles (Pasteurellosis)",
        "deskripsi": "Infeksi saluran napas oleh bakteri Pasteurella multocida.",
        "solusi": "Pisahkan dari kelinci lain, jaga kandang bersih dan berventilasi, "
                  "dan segera periksa ke dokter hewan untuk antibiotik.",
        "gejala": {"G06": 0.8, "G07": 0.9, "G08": 0.6, "G19": 0.6, "G09": 0.4,
                   "G22": 0.5, "G13": 0.3},
    },
    "P04": {
        "nama": "Coccidiosis",
        "deskripsi": "Infeksi protozoa Eimeria pada usus, berbahaya untuk kelinci muda.",
        "solusi": "Jaga kebersihan kandang, beri cairan elektrolit, dan konsultasi "
                  "ke dokter hewan untuk obat anti-koksidia.",
        "gejala": {"G10": 0.8, "G11": 0.7, "G12": 0.4, "G14": 0.6, "G09": 0.5, "G13": 0.4},
    },
    "P05": {
        "nama": "Kembung / GI Stasis",
        "deskripsi": "Pergerakan saluran cerna melambat atau berhenti; kondisi darurat.",
        "solusi": "Segera ke dokter hewan. Sediakan hay dan air, "
                  "dorong kelinci tetap bergerak ringan.",
        "gejala": {"G12": 0.9, "G20": 0.8, "G09": 0.7, "G13": 0.5},
    },
    "P06": {
        "nama": "Pododermatitis (Sore Hocks)",
        "deskripsi": "Radang dan luka pada telapak kaki akibat alas kandang kasar/lembap.",
        "solusi": "Ganti alas dengan yang lembut dan kering, bersihkan luka, "
                  "dan periksakan ke dokter hewan bila parah.",
        "gejala": {"G15": 0.9, "G16": 0.7, "G09": 0.3},
    },
    "P07": {
        "nama": "Ringworm (Dermatofitosis)",
        "deskripsi": "Infeksi jamur kulit, dapat menular ke manusia.",
        "solusi": "Gunakan sarung tangan saat menangani, beri antijamur sesuai "
                  "resep dokter hewan, dan desinfeksi kandang.",
        "gejala": {"G17": 0.9, "G03": 0.6, "G02": 0.6, "G01": 0.4},
    },
    "P08": {
        "nama": "Myxomatosis",
        "deskripsi": "Penyakit virus serius yang ditularkan serangga dan sangat mematikan.",
        "solusi": "Segera hubungi dokter hewan, isolasi, dan lindungi kandang dari "
                  "nyamuk/kutu. Vaksinasi bila tersedia.",
        "gejala": {"G18": 0.9, "G08": 0.5, "G13": 0.5, "G09": 0.4, "G19": 0.3},
    },
}

# Pilihan keyakinan pengguna -> CF user
PILIHAN_USER = [
    ("Tidak", 0.0),
    ("Tidak tahu", 0.2),
    ("Sedikit yakin", 0.4),
    ("Cukup yakin", 0.6),
    ("Yakin", 0.8),
    ("Sangat yakin", 1.0),
]
