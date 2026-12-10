
"""Pengujian context manager transaksi Kios."""

import pytest

from src.model.kios import Kios
from src.model.transaksi_kios import TransaksiKios


def buat_produk() -> Kios:
    """Membuat produk untuk pengujian transaksi."""
    return Kios("P001", "Pupuk Organik", 10000, 12000, 20)


def test_transaksi_berhasil_menyimpan_perubahan() -> None:
    produk = buat_produk()

    with TransaksiKios([produk]):
        produk._stok = 30
        produk._harga_jual = 15000

    assert produk._stok == 30
    assert produk._harga_jual == 15000


def test_transaksi_gagal_mengembalikan_semua_perubahan() -> None:
    produk = buat_produk()
    produk_awal = produk
    daftar = [produk]
    jumlah_awal = Kios.jumlah_terdaftar()

    with pytest.raises(RuntimeError, match="transaksi gagal"):
        with TransaksiKios(daftar):
            produk._kode = "P999"
            produk._nama = "Nama Berubah"
            produk._harga_modal = 20000
            produk._harga_jual = 25000
            produk._stok = 0

            daftar.append(
                Kios("P002", "Benih Jagung", 20000, 25000, 15)
            )
            daftar.remove(produk)

            raise RuntimeError("transaksi gagal")

    assert daftar == [produk_awal]
    assert produk._kode == "P001"
    assert produk._nama == "Pupuk Organik"
    assert produk._harga_modal == 10000
    assert produk._harga_jual == 12000
    assert produk._stok == 20
    assert Kios.jumlah_terdaftar() == jumlah_awal


def test_transaksi_meneruskan_exception_asli() -> None:
    produk = buat_produk()
    galat = RuntimeError("galat asli")

    with pytest.raises(RuntimeError) as hasil:
        with TransaksiKios([produk]):
            raise galat

    assert hasil.value is galat


def test_transaksi_tidak_mengubah_produk_jika_tidak_ada_galat() -> None:
    produk = buat_produk()
    daftar = [produk]

    with TransaksiKios(daftar):
        pass

    assert daftar == [produk]
    assert produk._stok == 20
    assert produk._harga_jual == 12000
