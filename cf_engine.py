"""Mesin inferensi Certainty Factor (CF)."""
from knowledge_base import PENYAKIT


def cf_kombinasi(cf_lama: float, cf_baru: float) -> float:
    """CF_combine = CF_lama + CF_baru * (1 - CF_lama)  (untuk CF positif)."""
    return cf_lama + cf_baru * (1 - cf_lama)


def hitung_cf(jawaban: dict) -> list:
    """
    jawaban: {kode_gejala: cf_user}
    Return list hasil (urut CF tertinggi). Tiap item berisi juga 'langkah'
    yaitu rincian perhitungan tiap gejala.
    """
    hasil = []
    for kode, p in PENYAKIT.items():
        cf_total = 0.0
        langkah = []
        for g, cf_pakar in p["gejala"].items():
            cf_user = jawaban.get(g, 0.0)
            if cf_user <= 0:
                continue
            cf_h = cf_pakar * cf_user
            cf_lama = cf_total
            cf_total = cf_kombinasi(cf_lama, cf_h)
            langkah.append({
                "gejala": g, "cf_pakar": cf_pakar, "cf_user": cf_user,
                "cf_h": cf_h, "cf_lama": cf_lama, "cf_baru": cf_total,
            })
        if langkah:
            hasil.append({
                "kode": kode,
                "nama": p["nama"],
                "deskripsi": p["deskripsi"],
                "solusi": p["solusi"],
                "cf": cf_total,
                "persen": round(cf_total * 100, 2),
                "gejala_cocok": [s["gejala"] for s in langkah],
                "langkah": langkah,
            })
    hasil.sort(key=lambda x: x["cf"], reverse=True)
    return hasil


def kategori(cf: float) -> str:
    if cf >= 0.8:
        return "Keyakinan sangat tinggi"
    if cf >= 0.6:
        return "Keyakinan tinggi"
    if cf >= 0.4:
        return "Keyakinan sedang"
    return "Keyakinan rendah"
