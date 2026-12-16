"""Pengujian untuk fungsi singledispatch."""

from src.format_nilai import sebagai_teks


def test_format_bilangan_bulat() -> None:
    assert sebagai_teks(1500000) == "Rp1.500.000"


def test_format_boolean_benar() -> None:
    assert sebagai_teks(True) == "Ya"


def test_format_boolean_salah() -> None:
    assert sebagai_teks(False) == "Tidak"


def test_format_float() -> None:
    assert sebagai_teks(0.75) == "75.0%"


def test_format_teks() -> None:
    assert sebagai_teks("  Kampar  ") == "Kampar"


def test_format_daftar() -> None:
    assert sebagai_teks([1000, 2000]) == "Rp1.000, Rp2.000"


def test_format_daftar_campuran() -> None:
    assert sebagai_teks([1000, True, "Riau"]) == "Rp1.000, Ya, Riau"


def test_format_daftar_kosong() -> None:
    assert sebagai_teks([]) == ""


def test_format_nilai_teks_umum() -> None:
    assert sebagai_teks(None) == "None"


def test_format_nilai_integer_nol() -> None:
    assert sebagai_teks(0) == "Rp0"


def test_format_float_nol() -> None:
    assert sebagai_teks(0.0) == "0.0%"


def test_format_teks_kosong() -> None:
    assert sebagai_teks("") == ""