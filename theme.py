"""Palet warna & konstanta tema."""
from kivy.utils import get_color_from_hex as h

PRIMARY = h("#0F766E")
PRIMARY_DARK = h("#0B4F4A")
PRIMARY_MID = h("#14A394")
PRIMARY_LIGHT = h("#D9F3EF")
BG = h("#F2F6F5")
WHITE = (1, 1, 1, 1)
TEXT = h("#1F2937")
MUTED = h("#6B7280")
LINE = h("#E3E9E8")
AMBER = h("#F59E0B")
AMBER_LIGHT = h("#FEF3C7")
RED = h("#DC2626")
RED_LIGHT = h("#FEE2E2")
GREEN = h("#16A34A")
PINK = h("#F9A8D4")


def warna_cf(cf: float):
    """Warna sesuai tingkat keyakinan."""
    if cf >= 0.8:
        return PRIMARY
    if cf >= 0.6:
        return GREEN
    if cf >= 0.4:
        return AMBER
    return h("#F97316")
