# Pakar Kelinci - Sistem Pakar Penyakit Kelinci (Certainty Factor)

## Struktur
- main.py            : logika aplikasi & layar
- ui.kv              : desain tampilan
- widgets.py         : komponen kustom (kartu, gauge, tombol, logo)
- theme.py           : warna tema
- cf_engine.py       : perhitungan Certainty Factor
- knowledge_base.py  : gejala, penyakit, nilai CF pakar (edit di sini)
- assets/            : font ikon Material Icons (Apache License 2.0)

## Jalankan di komputer
    conda activate kelinci
    python main.py

## Build APK (Linux / WSL2 / Google Colab)
    pip install buildozer cython
    buildozer android debug
