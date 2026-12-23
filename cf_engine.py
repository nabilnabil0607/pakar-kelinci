"""Mesin inferensi Certainty Factor (CF).

Rumus mengikuti Sajida dkk. (2024), hal. 104:
    CF(H,E)      = CF(user) x CF(pakar)
    CF gabungan  = CF lama + CF baru x (1 - CF lama)      (kedua CF > 0)
Untuk jawaban "tidak" (CF negatif) dipakai rumus gabungan standar:
    kedua CF < 0 : CF lama + CF baru x (1 + CF lama)
    beda tanda   : (CF lama + CF baru) / (1 - min(|CF lama|, |CF baru|))
Rumus kedua CF > 0 dan kedua CF < 0 ada di Burhani dkk. (2014), hal. 2.
"""
from knowledge_base import PENYAKIT


def cf_kombinasi(cf_lama: float, cf_baru: float) -> float:
    """Gabungan dua CF, mengikuti tanda keduanya."""
    if cf_lama >= 0 and cf_baru >= 0:
        return cf_lama + cf_baru * (1 - cf_lama)
    if cf_lama <= 0 and cf_baru <= 0:
        return cf_lama + cf_baru * (1 + cf_lama)
    penyebut = 1 - min(abs(cf_lama), abs(cf_baru))
    if penyebut == 0:
        return 0.0
    return (cf_lama + cf_baru) / penyebut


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
            # "Tidak tahu" (0) atau bobot pakar 0 tidak ikut dihitung
            if cf_user == 0 or cf_pakar <= 0:
                continue
            cf_h = cf_pakar * cf_user
            cf_lama = cf_total
            cf_total = cf_kombinasi(cf_lama, cf_h)
            langkah.append({
                "gejala": g, "cf_pakar": cf_pakar, "cf_user": cf_user,
                "cf_h": cf_h, "cf_lama": cf_lama, "cf_baru": cf_total,
            })
        # hanya penyakit dengan CF akhir positif yang ditampilkan
        if langkah and cf_total > 0:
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
    """Istilah tingkat keyakinan mengikuti Tabel 3 Sajida dkk. (2024):
    nilai CF dipetakan ke istilah dengan batas bawah terdekat."""
    if cf >= 1.0:
        return "Pasti"
    if cf >= 0.8:
        return "Hampir pasti"
    if cf >= 0.6:
        return "Kemungkinan besar"
    if cf >= 0.4:
        return "Mungkin"
    return "Tidak tahu"
