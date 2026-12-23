"""Widget kustom: kartu, tombol, gauge, ikon, logo kelinci, dll."""
import os

from kivy.animation import Animation
from kivy.graphics import (Color, Ellipse, Line, Rectangle, RoundedRectangle,
                           StencilPop, StencilPush, StencilUnUse, StencilUse)
from kivy.graphics.texture import Texture
from kivy.metrics import dp
from kivy.properties import (BooleanProperty, ListProperty, NumericProperty,
                             StringProperty)
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget

import theme as T

BASE = os.path.dirname(os.path.abspath(__file__))
ICON_FONT = os.path.join(BASE, "assets", "MaterialIcons-Regular.ttf")

ICONS = {
    "home": "\ue88a", "history": "\ue889", "info": "\ue88e", "pets": "\ue91d",
    "hospital": "\ue548", "back": "\ue5c4", "forward": "\ue5c8",
    "chevron": "\ue5cc", "check": "\ue86c", "warning": "\ue002",
    "delete": "\ue872", "bug": "\ue868", "healing": "\ue3f3",
    "list": "\ue0ee", "book": "\uea19", "bulb": "\ue0f0", "play": "\ue037",
    "medical": "\uf109", "science": "\uea4b", "fact": "\uf0c5",
    "calc": "\uea5f", "assign": "\ue85d", "sick": "\uf220",
}


class Txt(Label):
    """Label teks yang tinggi-nya mengikuti isi."""


class Icon(Label):
    icon = StringProperty("")

    def __init__(self, **kw):
        kw.setdefault("font_name", ICON_FONT)
        super().__init__(**kw)

    def on_icon(self, _, value):
        self.text = ICONS.get(value, "")


class IconBtn(ButtonBehavior, Icon):
    pass


class Card(BoxLayout):
    bg = ListProperty(T.WHITE)
    radius = NumericProperty(dp(18))


class ListTile(ButtonBehavior, Card):
    title = StringProperty("")
    subtitle = StringProperty("")
    icon = StringProperty("pets")
    trailing = StringProperty("chevron")


class MenuTile(ButtonBehavior, Card):
    title = StringProperty("")
    subtitle = StringProperty("")
    icon = StringProperty("pets")


class IconBadge(FloatLayout):
    icon = StringProperty("pets")
    bg = ListProperty(T.PRIMARY_LIGHT)
    fg = ListProperty(T.PRIMARY)


class RoundBtn(ButtonBehavior, Label):
    bg = ListProperty(T.PRIMARY)
    fg = ListProperty(T.WHITE)


class Badge(Label):
    bg = ListProperty(T.PRIMARY_LIGHT)


class PillBar(Widget):
    value = NumericProperty(0)          # 0..1
    track = ListProperty(T.LINE)
    fill = ListProperty(T.PRIMARY)


class Body(BoxLayout):
    pass


class Page(ScrollView):
    """ScrollView yang meneruskan anak-anaknya ke dalam Body."""

    def add_widget(self, widget, *args, **kw):
        if isinstance(widget, Body):
            return super().add_widget(widget, *args, **kw)
        return self.ids.body.add_widget(widget, *args, **kw)

    @property
    def body(self):
        return self.ids.body


class GradientBox(BoxLayout):
    c1 = ListProperty(T.PRIMARY_MID)
    c2 = ListProperty(T.PRIMARY)
    corner = NumericProperty(dp(26))

    def __init__(self, **kw):
        super().__init__(**kw)
        with self.canvas.before:
            StencilPush()
            self._mask = RoundedRectangle(pos=self.pos, size=self.size)
            StencilUse()
            Color(1, 1, 1, 1)
            self._rect = Rectangle(pos=self.pos, size=self.size)
            StencilUnUse()
            self._mask2 = RoundedRectangle(pos=self.pos, size=self.size)
            StencilPop()
        self.bind(pos=self._upd, size=self._upd, c1=self._upd, c2=self._upd,
                  corner=self._upd)
        self._upd()

    def _upd(self, *_):
        n = 64
        tex = Texture.create(size=(1, n), colorfmt="rgba")
        buf = []
        for i in range(n):          # baris 0 = bawah
            t = i / (n - 1)
            c = [self.c2[k] + (self.c1[k] - self.c2[k]) * t for k in range(4)]
            buf += [int(v * 255) for v in c]
        tex.blit_buffer(bytes(buf), colorfmt="rgba", bufferfmt="ubyte")
        tex.mag_filter = "linear"
        tex.wrap = "clamp_to_edge"
        self._rect.texture = tex
        for r in (self._rect, self._mask, self._mask2):
            r.pos = self.pos
            r.size = self.size
        rad = [0, 0, self.corner, self.corner]
        self._mask.radius = rad
        self._mask2.radius = rad


class AppBar(GradientBox):
    title = StringProperty("")
    show_back = BooleanProperty(True)


class Gauge(FloatLayout):
    value = NumericProperty(0)          # 0..100
    color = ListProperty(T.PRIMARY)
    thickness = NumericProperty(dp(13))

    def __init__(self, **kw):
        super().__init__(**kw)
        self.bind(pos=self._draw, size=self._draw, value=self._draw,
                  color=self._draw)
        self._draw()

    def _draw(self, *_):
        c = self.canvas.before
        c.clear()
        s = min(self.width, self.height) - self.thickness
        if s <= 0:
            return
        cx, cy = self.center
        with c:
            Color(*T.LINE)
            Line(circle=(cx, cy, s / 2), width=self.thickness / 2)
            if self.value > 0.5:
                Color(*self.color)
                Line(circle=(cx, cy, s / 2, 0, 360 * min(self.value, 100) / 100),
                     width=self.thickness / 2, cap="round")


class LevelDots(Widget):
    """5 titik yang menunjukkan tingkat keyakinan (0-5)."""
    level = NumericProperty(0)
    dot_color = ListProperty(T.PRIMARY)

    def __init__(self, **kw):
        super().__init__(**kw)
        self.bind(pos=self._draw, size=self._draw, level=self._draw,
                  dot_color=self._draw)
        self._draw()

    def _draw(self, *_):
        self.canvas.clear()
        d = dp(9)
        gap = (self.width - 5 * d) / 4 if self.width > 5 * d else dp(3)
        with self.canvas:
            for i in range(5):
                Color(*(self.dot_color if i < self.level else T.LINE))
                Ellipse(pos=(self.x + i * (d + gap), self.center_y - d / 2),
                        size=(d, d))


class OptionBtn(ButtonBehavior, BoxLayout):
    text = StringProperty("")
    level = NumericProperty(0)
    negatif = BooleanProperty(False)
    selected = BooleanProperty(False)


class NavItem(ButtonBehavior, BoxLayout):
    icon = StringProperty("home")
    text = StringProperty("")
    active = BooleanProperty(False)


class BottomNav(BoxLayout):
    current = StringProperty("home")


class BarRow(BoxLayout):
    """Baris: nama + persen + bar."""
    name = StringProperty("")
    persen = NumericProperty(0)
    warna = ListProperty(T.PRIMARY)
    label_persen = StringProperty("")


class ResultHero(Card):
    nama = StringProperty("")
    persen = NumericProperty(0)
    kategori = StringProperty("")
    deskripsi = StringProperty("")
    warna = ListProperty(T.PRIMARY)

    def animasi(self, target):
        self.persen = 0
        Animation(persen=target, d=1.0, t="out_cubic").start(self)


class RabbitLogo(Widget):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.bind(pos=self._draw, size=self._draw)
        self._draw()

    def _draw(self, *_):
        self.canvas.clear()
        s = min(self.size)
        if s <= 0:
            return
        cx, cy = self.center
        with self.canvas:
            Color(1, 1, 1, 0.16)
            Ellipse(pos=(cx - s / 2, cy - s / 2), size=(s, s))
            # telinga
            Color(1, 1, 1, 1)
            for dx in (-0.23, 0.08):
                RoundedRectangle(pos=(cx + s * dx, cy + s * 0.0),
                                 size=(s * 0.15, s * 0.40),
                                 radius=[s * 0.075] * 4)
            Color(*T.PINK)
            for dx in (-0.195, 0.115):
                RoundedRectangle(pos=(cx + s * dx, cy + s * 0.06),
                                 size=(s * 0.08, s * 0.27),
                                 radius=[s * 0.04] * 4)
            # kepala
            Color(1, 1, 1, 1)
            Ellipse(pos=(cx - s * 0.29, cy - s * 0.31), size=(s * 0.58, s * 0.48))
            # mata
            Color(*T.PRIMARY_DARK)
            for dx in (-0.14, 0.07):
                Ellipse(pos=(cx + s * dx, cy - s * 0.10), size=(s * 0.07, s * 0.09))
            # hidung
            Color(*T.PINK)
            Ellipse(pos=(cx - s * 0.04, cy - s * 0.19), size=(s * 0.08, s * 0.06))
