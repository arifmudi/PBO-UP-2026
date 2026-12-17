
"""Pengujian model produk Kios."""

import pytest

from src.format_nilai import baca_rupiah
from src.model.exception import TarifTidakValid
from src.model.kios import Kios
from src.model.kios_exception import (
    BarisPendataanRusak,
    DataKiosTidakValid,
    HargaProdukTidakValid,
    KodeProdukTidakValid,
    KiosError,
    MarginTidakMemenuhi,
    NamaProdukTidakValid,
    StokProdukTidakValid,
)


@pytest.fixture
def produk() -> Kios:
    """Menyediakan produk untuk pengujian."""
    return Kios("P001", "Pupuk Organik", 10000, 12000, 20)


def test_produk_dapat_dibuat(produk: Kios) -> None:
    assert produk._kode == "P001"
    assert produk._nama == "Pupuk Organik"
    assert produk._harga_modal == 10000
    assert produk._harga_jual == 12000
    assert produk._stok == 20


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios("", "Pupuk", 10000, 12000)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(NamaProdukTidakValid):
        Kios("P001", " ", 10000, 12000)


def test_harga_modal_nol_ditolak() -> None:
    with pytest.raises(HargaProdukTidakValid):
        Kios("P001", "Pupuk", 0, 12000)


def test_harga_jual_nol_ditolak() -> None:
    with pytest.raises(HargaProdukTidakValid):
        Kios("P001", "Pupuk", 10000, 0)


def test_margin_tidak_memenuhi_ditolak() -> None:
    with pytest.raises(MarginTidakMemenuhi):
        Kios("P001", "Pupuk", 10000, 10500)


def test_stok_negatif_ditolak() -> None:
    with pytest.raises(StokProdukTidakValid):
        Kios("P001", "Pupuk", 10000, 12000, -1)


def test_format_baris_salah_ditolak() -> None:
    with pytest.raises(BarisPendataanRusak):
        Kios.dari_baris("P001;Pupuk;10000")


def test_konversi_harga_gagal_menyimpan_cause() -> None:
    with pytest.raises(HargaProdukTidakValid) as hasil:
        Kios.dari_baris("P001;Pupuk;sepuluh;12000;20")

    assert isinstance(hasil.value.__cause__, ValueError)


def test_baca_rupiah_menyimpan_value_error_sebagai_cause() -> None:
    """Memastikan ValueError tersimpan dalam __cause__."""
    with pytest.raises(TarifTidakValid) as hasil:
        baca_rupiah("bukan-angka")

    assert isinstance(hasil.value.__cause__, ValueError)


def test_baca_rupiah_mengubah_teks_menjadi_angka() -> None:
    """Memastikan teks rupiah berhasil dikonversi."""
    assert baca_rupiah("Rp12.000") == 12000


def test_data_kios_mewarisi_value_error() -> None:
    assert issubclass(DataKiosTidakValid, ValueError)


def test_exception_kios_mewarisi_kios_error() -> None:
    assert issubclass(KodeProdukTidakValid, KiosError)


def test_dari_baris_membuat_produk() -> None:
    produk = Kios.dari_baris(
        "P002;Benih Jagung;20000;25000;15"
    )

    assert produk._kode == "P002"
    assert produk._nama == "Benih Jagung"
    assert produk._stok == 15


def test_harga_wajar_memenuhi_margin() -> None:
    assert Kios.harga_wajar(10000, 11000)


def test_harga_wajar_menolak_margin_kurang() -> None:
    assert not Kios.harga_wajar(10000, 10500)


def test_format_daftar_menampilkan_produk(produk: Kios) -> None:
    hasil = produk.format_daftar()

    assert "P001" in hasil
    assert "Pupuk Organik" in hasil
    assert "12.000" in hasil


def test_ringkasan_menampilkan_produk(produk: Kios) -> None:
    hasil = produk.ringkasan()

    assert "Pupuk Organik" in hasil
    assert "12.000" in hasil
    assert "20" in hasil
