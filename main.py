"""Pakar Kelinci - Sistem Pakar Penyakit Kelinci (Certainty Factor).
Aplikasi Android berbasis Python + Kivy."""
import json
import os
from datetime import datetime

from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.factory import Factory
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import (BooleanProperty, NumericProperty, StringProperty)
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import (FadeTransition, Screen, SlideTransition)
from kivy.utils import platform

import theme as T
from cf_engine import hitung_cf, kategori
from knowledge_base import (GEJALA, PENYAKIT, PILIHAN_USER, SUMBER_CF,
                            SUMBER_UTAMA)
from widgets import (BASE, BarRow, Card, ListTile, OptionBtn, ResultHero,
                     RoundBtn, Txt, Badge)  # noqa: F401  (registrasi widget)

Builder.load_file(os.path.join(BASE, "ui.kv"))

Window.clearcolor = T.BG
if platform in ("win", "linux", "macosx"):
    Window.size = (400, 800)       # ukuran ponsel saat uji di komputer

NAV = ["home", "penyakit", "gejala", "riwayat", "tentang"]
PARENT = {"konsultasi": "home", "hasil": "home",
          "rincian": "hasil", "detail": "penyakit"}
NAMA_CF = {v: n for n, v in PILIHAN_USER}
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun",
         "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


# ───────────── helper pembuat tampilan ─────────────
def H2(text, color=None):
    w = Factory.H2(text=text)
    if color:
        w.color = color
    return w


def info_card(judul, isi, bg=None, fg=None):
    c = Card()
    if bg:
        c.bg = bg
    c.add_widget(H2(judul, fg))
    t = Txt(text=isi)
    if fg:
        t.color = fg
    c.add_widget(t)
    return c


def fmt_waktu(dt=None):
    dt = dt or datetime.now()
    return f"{dt.day} {BULAN[dt.month - 1]} {dt.year}, {dt:%H:%M}"


# ───────────── root & layar ─────────────
class Root(BoxLayout):
    show_nav = BooleanProperty(True)
    nav_current = StringProperty("home")


class PageScreen(Screen):
    title = StringProperty("")
    show_back = BooleanProperty(True)

    @property
    def body(self):
        return self.ids.page.body


class HomeScreen(Screen):
    pass


class KonsultasiScreen(Screen):
    index = NumericProperty(0)
    total = NumericProperty(len(GEJALA))
    kode = StringProperty("")
    teks = StringProperty("")

    def on_kv_post(self, base):
        self.codes = list(GEJALA)
        self.answers = {}
        self.opts = []
        self._lock = False
        for i, (nama, _) in enumerate(PILIHAN_USER):
            w = OptionBtn(text=nama, level=round(abs(PILIHAN_USER[i][1]) * 5),
                          negatif=PILIHAN_USER[i][1] < 0)
            w.bind(on_release=lambda inst, i=i: self.pilih(i))
            self.ids.opts.add_widget(w)
            self.opts.append(w)
        self.mulai()

    def mulai(self):
        self.answers = {}
        self.index = 0
        self._lock = False
        self.tampil()

    def tampil(self):
        self.kode = self.codes[self.index]
        self.teks = GEJALA[self.kode]
        pilih = self.answers.get(self.kode)
        for i, w in enumerate(self.opts):
            w.selected = pilih is not None and PILIHAN_USER[i][1] == pilih

    def pilih(self, i):
        if self._lock:
            return
        self._lock = True
        self.answers[self.kode] = PILIHAN_USER[i][1]
        for j, w in enumerate(self.opts):
            w.selected = (j == i)
        Clock.schedule_once(lambda dt: self.next(), 0.22)

    def next(self):
        self._lock = False
        if self.index + 1 >= self.total:
            App.get_running_app().selesai(
                {k: self.answers.get(k, 0.0) for k in self.codes})
        else:
            self.index += 1
            self.tampil()

    def prev(self):
        if self.index > 0:
            self.index -= 1
            self.tampil()
        else:
            App.get_running_app().back()


class HasilScreen(PageScreen):
    def isi(self, hasil, jawaban):
        body = self.body
        body.clear_widgets()
        self.ids.page.scroll_y = 1
        if not hasil:
            body.add_widget(info_card(
                "Tidak ada penyakit terdeteksi",
                "Tidak ada penyakit yang cocok dengan gejala yang Anda pilih. "
                "Ulangi konsultasi dan pilih tingkat keyakinan di atas \"Tidak\" "
                "untuk gejala yang dialami."))
        else:
            top = hasil[0]
            hero = ResultHero(nama=top["nama"], kategori=kategori(top["cf"]),
                              deskripsi=top["deskripsi"],
                              warna=T.warna_cf(top["cf"]))
            body.add_widget(hero)
            hero.animasi(top["persen"])

            body.add_widget(info_card("Saran Penanganan", top["solusi"]))

            dipilih = [(g, v) for g, v in jawaban.items() if v > 0]
            baris = "\n".join(
                f"- {GEJALA[g]}  [color=#6B7280]({NAMA_CF.get(v, '')})[/color]"
                for g, v in dipilih)
            body.add_widget(info_card("Gejala yang Anda pilih", baris))

            kartu = Card()
            kartu.add_widget(H2("Semua Kemungkinan"))
            for h in hasil:
                kartu.add_widget(BarRow(
                    name=h["nama"], persen=h["persen"],
                    warna=T.warna_cf(h["cf"]),
                    label_persen=f"{h['persen']:.1f}%"))
            body.add_widget(kartu)

            btn = RoundBtn(text="Lihat Rincian Perhitungan CF",
                           bg=T.PRIMARY_LIGHT, fg=T.PRIMARY_DARK)
            btn.bind(on_release=lambda *_: App.get_running_app().rincian())
            body.add_widget(btn)

        body.add_widget(info_card(
            "Penting",
            "Hasil ini hanya diagnosa awal berdasarkan gejala yang Anda "
            "laporkan. Konsultasikan ke dokter hewan untuk pemeriksaan dan "
            "pengobatan yang tepat.",
            bg=T.AMBER_LIGHT, fg=[0.47, 0.27, 0.03, 1]))

        ulang = RoundBtn(text="Konsultasi Ulang")
        ulang.bind(on_release=lambda *_: App.get_running_app().mulai())
        body.add_widget(ulang)


class RincianScreen(PageScreen):
    def isi(self, top):
        body = self.body
        body.clear_widgets()
        self.ids.page.scroll_y = 1
        body.add_widget(info_card(
            top["nama"],
            "Rumus yang dipakai:\n"
            "[b]CF(H,E) = CF pakar x CF user[/b]\n"
            "[b]CF gabungan = CF lama + CF baru x (1 - CF lama)[/b]\n"
            "Bila ada jawaban \"tidak\" (CF negatif), rumus gabungannya "
            "disesuaikan, lihat bagian Tentang."))
        for i, s in enumerate(top["langkah"], 1):
            teks = (f"CF pakar {s['cf_pakar']:.2f} x CF user {s['cf_user']:.2f}"
                    f" = [b]{s['cf_h']:.3f}[/b]\n")
            if i == 1:
                teks += f"CF gabungan = [b]{s['cf_baru']:.4f}[/b]"
            elif s['cf_lama'] < 0 or s['cf_h'] < 0:
                teks += (f"CF gabungan (CF lama {s['cf_lama']:.4f}, "
                         f"rumus tanda berbeda/negatif) = [b]{s['cf_baru']:.4f}[/b]")
            else:
                teks += (f"CF gabungan = {s['cf_lama']:.4f} + {s['cf_h']:.3f}"
                         f" x (1 - {s['cf_lama']:.4f}) = [b]{s['cf_baru']:.4f}[/b]")
            body.add_widget(info_card(f"{i}. {s['gejala']}  {GEJALA[s['gejala']]}", teks))
        hasil = info_card(
            "Hasil Akhir",
            f"CF akhir = {top['cf']:.4f}\nPersentase = [b]{top['persen']:.2f}%[/b]",
            bg=T.PRIMARY_DARK, fg=(1, 1, 1, 1))
        body.add_widget(hasil)


class PenyakitScreen(PageScreen):
    def on_kv_post(self, base):
        for kode, p in PENYAKIT.items():
            t = ListTile(title=p["nama"], icon="hospital",
                         subtitle=f"{len(p['gejala'])} gejala terkait")
            t.bind(on_release=lambda inst, k=kode:
                   App.get_running_app().buka_penyakit(k))
            self.body.add_widget(t)


class DetailScreen(PageScreen):
    def isi(self, kode):
        p = PENYAKIT[kode]
        body = self.body
        body.clear_widgets()
        self.ids.page.scroll_y = 1
        body.add_widget(info_card("Tentang Penyakit", p["deskripsi"]))
        kartu = Card()
        kartu.add_widget(H2("Gejala & Bobot Pakar"))
        for g, cf in sorted(p["gejala"].items(), key=lambda x: -x[1]):
            kartu.add_widget(BarRow(name=GEJALA[g], persen=cf * 100,
                                    warna=T.warna_cf(cf),
                                    label_persen=f"{cf:.2f}"))
        body.add_widget(kartu)
        body.add_widget(info_card("Penanganan", p["solusi"]))
        body.add_widget(info_card(
            "Sumber Data",
            f"Nilai bobot pakar: {SUMBER_CF}.\n"
            "Pakar: Drh. Idham Fahmi, UPTD Rumah Sakit Hewan Sumatera Barat."))


class GejalaScreen(PageScreen):
    def on_kv_post(self, base):
        for g, teks in GEJALA.items():
            n = sum(1 for p in PENYAKIT.values() if g in p["gejala"])
            self.body.add_widget(ListTile(
                title=teks, icon="healing", trailing="",
                subtitle=f"{g}  |  terkait {n} penyakit"))


class RiwayatScreen(PageScreen):
    def on_pre_enter(self, *a):
        self.muat()

    def muat(self):
        app = App.get_running_app()
        body = self.body
        body.clear_widgets()
        data = app.load_riwayat()
        if not data:
            body.add_widget(info_card(
                "Belum ada riwayat",
                "Hasil konsultasi yang Anda lakukan akan tersimpan di sini."))
            return
        for e in data:
            t = ListTile(title=e["nama"], icon="history",
                         subtitle=f"{e['waktu']}  |  {e['persen']:.1f}%")
            t.bind(on_release=lambda inst, e=e: app.buka_riwayat(e))
            body.add_widget(t)
        hapus = RoundBtn(text="Hapus Semua Riwayat", bg=T.RED_LIGHT, fg=T.RED)
        hapus.bind(on_release=lambda *_: (app.hapus_riwayat(), self.muat()))
        body.add_widget(hapus)


class TentangScreen(PageScreen):
    def on_kv_post(self, base):
        b = self.body
        b.add_widget(info_card(
            "Pakar Kelinci  v1.0",
            "Aplikasi sistem pakar untuk membantu pemilik mendiagnosa awal "
            "penyakit pada kelinci berdasarkan gejala yang terlihat."))
        b.add_widget(info_card(
            "Metode Certainty Factor",
            "Setiap gejala memiliki bobot keyakinan pakar. Anda memberi "
            "tingkat keyakinan pada gejala, lalu sistem menggabungkan semuanya:\n\n"
            "[b]CF(H,E) = CF pakar x CF user[/b]\n"
            "[b]CF gabungan = CF lama + CF baru x (1 - CF lama)[/b]\n\n"
            "Bila CF lama dan CF baru sama-sama negatif:\n"
            "[b]CF lama + CF baru x (1 + CF lama)[/b]\n"
            "Bila tandanya berbeda:\n"
            "[b](CF lama + CF baru) / (1 - nilai terkecil dari |CF lama| dan |CF baru|)[/b]"))
        b.add_widget(info_card(
            "Sumber Basis Pengetahuan",
            "Daftar penyakit, daftar gejala, dan seluruh nilai CF pakar diambil "
            "dari jurnal berikut (Tabel 1, 2, dan 4):\n\n" + SUMBER_UTAMA + "\n\n"
            "Pakar: Drh. Idham Fahmi, UPTD Rumah Sakit Hewan Sumatera Barat.\n"
            "Uraian dan penanganan penyakit dikutip dari Sari dkk. (2022), "
            "MEANS 7(2), 215-221, bila tersedia."))
        skala = "\n".join(f"{n}  =  {v:.1f}" for n, v in PILIHAN_USER)
        b.add_widget(info_card("Skala Keyakinan Pengguna (Tabel 3)", skala))
        b.add_widget(info_card(
            "Penting",
            "Aplikasi ini bukan pengganti dokter hewan. Bila kelinci tampak "
            "sakit parah, segera bawa ke klinik hewan.",
            bg=T.AMBER_LIGHT, fg=[0.47, 0.27, 0.03, 1]))


# ───────────── aplikasi ─────────────
class PakarKelinciApp(App):
    title = "Pakar Kelinci"
    n_gejala = NumericProperty(len(GEJALA))
    n_penyakit = NumericProperty(len(PENYAKIT))

    def build(self):
        self.rw = Root()
        self.sm = self.rw.ids.sm
        self.last = None
        self.sm.add_widget(HomeScreen(name="home"))
        self.sm.add_widget(KonsultasiScreen(name="konsultasi"))
        self.sm.add_widget(HasilScreen(name="hasil", title="Hasil Diagnosa"))
        self.sm.add_widget(RincianScreen(name="rincian", title="Rincian Perhitungan"))
        self.sm.add_widget(PenyakitScreen(name="penyakit", title="Data Penyakit",
                                          show_back=False))
        self.sm.add_widget(DetailScreen(name="detail", title="Detail Penyakit"))
        self.sm.add_widget(GejalaScreen(name="gejala", title="Daftar Gejala",
                                        show_back=False))
        self.sm.add_widget(RiwayatScreen(name="riwayat", title="Riwayat",
                                         show_back=False))
        self.sm.add_widget(TentangScreen(name="tentang", title="Tentang",
                                         show_back=False))
        Window.bind(on_keyboard=self.on_back_key)
        return self.rw

    # navigasi
    def go(self, name, back=False):
        cur = self.sm.current
        if name == cur:
            return
        if name in NAV and cur in NAV:
            self.sm.transition = FadeTransition(duration=0.12)
        else:
            self.sm.transition = SlideTransition(
                direction="right" if back else "left", duration=0.22)
        self.sm.current = name
        self.rw.show_nav = name in NAV
        if name in NAV:
            self.rw.nav_current = name

    def back(self):
        self.go(PARENT.get(self.sm.current, "home"), back=True)

    def on_back_key(self, window, key, *args):
        if key == 27:
            cur = self.sm.current
            if cur == "home":
                return False
            if cur in NAV:
                self.go("home", back=True)
            else:
                self.back()
            return True
        return False

    # alur konsultasi
    def mulai(self):
        self.sm.get_screen("konsultasi").mulai()
        self.go("konsultasi")

    def selesai(self, jawaban):
        hasil = hitung_cf(jawaban)
        self.last = hasil
        self.simpan_riwayat({
            "waktu": fmt_waktu(),
            "nama": hasil[0]["nama"] if hasil else "Tidak terdeteksi",
            "persen": hasil[0]["persen"] if hasil else 0.0,
            "jawaban": jawaban,
        })
        self.sm.get_screen("hasil").isi(hasil, jawaban)
        self.go("hasil")

    def rincian(self):
        if self.last:
            self.sm.get_screen("rincian").isi(self.last[0])
            self.go("rincian")

    def buka_penyakit(self, kode):
        scr = self.sm.get_screen("detail")
        scr.title = PENYAKIT[kode]["nama"]
        scr.isi(kode)
        self.go("detail")

    def buka_riwayat(self, entry):
        hasil = hitung_cf(entry["jawaban"])
        self.last = hasil
        self.sm.get_screen("hasil").isi(hasil, entry["jawaban"])
        self.go("hasil")

    # penyimpanan riwayat
    def _file(self):
        try:
            folder = self.user_data_dir
        except Exception:
            folder = os.path.join(os.path.expanduser("~"), ".pakarkelinci")
        os.makedirs(folder, exist_ok=True)
        return os.path.join(folder, "riwayat.json")

    def load_riwayat(self):
        try:
            with open(self._file(), encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []

    def simpan_riwayat(self, entry):
        data = [entry] + self.load_riwayat()
        try:
            with open(self._file(), "w", encoding="utf-8") as f:
                json.dump(data[:50], f, ensure_ascii=False)
        except Exception:
            pass

    def hapus_riwayat(self):
        try:
            os.remove(self._file())
        except Exception:
            pass


if __name__ == "__main__":
    PakarKelinciApp().run()
