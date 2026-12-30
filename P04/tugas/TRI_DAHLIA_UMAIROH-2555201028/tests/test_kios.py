import pytest
from src.model.kios import Kios


def test_kios_produk_valid() -> None:
    kios = Kios("Beras", 20, 10000, 12000)
    assert kios.nama_produk == "Beras"
    assert kios.stok == 20
    assert kios.harga_modal == 10000
    assert kios.harga_jual == 12000


def test_tolak_nama_kosong() -> None:
    with pytest.raises(ValueError):
        Kios("", 10, 10000, 12000)


def test_tolak_stok_negatif() -> None:
    with pytest.raises(ValueError):
        Kios("Beras", -1, 10000, 12000)


def test_tolak_harga_modal_nol() -> None:
    with pytest.raises(ValueError):
        Kios("Beras", 10, 0, 12000)


def test_tolak_harga_jual_di_bawah_margin() -> None:
    with pytest.raises(ValueError):
        Kios("Beras", 10, 10000, 10500)


def test_tolak_harga_jual_negatif() -> None:
    with pytest.raises(ValueError):
        Kios("Beras", 10, 10000, -100)


def test_harga_jual_wajar() -> None:
    assert Kios.harga_jual_wajar(10000, 11000)


def test_harga_jual_tidak_wajar() -> None:
    assert not Kios.harga_jual_wajar(10000, 10500)


def test_harga_modal_nol_tidak_wajar() -> None:
    assert not Kios.harga_jual_wajar(0, 12000)


def test_dari_baris_valid() -> None:
    kios = Kios.dari_baris("Gula;15;12000;14000")
    assert kios.nama_produk == "Gula"
    assert kios.stok == 15


def test_dari_baris_tidak_lengkap() -> None:
    with pytest.raises(ValueError):
        Kios.dari_baris("Gula;15;12000")


def test_dari_baris_stok_bukan_angka() -> None:
    with pytest.raises(ValueError):
        Kios.dari_baris("Gula;abc;12000;14000")


def test_counter_produk_bertambah() -> None:
    awal = Kios.jumlah_produk()
    Kios("Minyak", 10, 15000, 17000)
    akhir = Kios.jumlah_produk()
    assert akhir - awal == 1


def test_tampilkan_produk() -> None:
    kios = Kios("Beras", 20, 10000, 12000)
    hasil = kios.tampilkan()
    assert "Beras" in hasil
    assert "20" in hasil
    assert "12,000" in hasil
