
"""Pengujian penerjemah galat Kios."""

import pytest
from src.model.kios_exception import (
    BarisPendataanRusak,
    HargaProdukTidakValid,
    KiosError,
    KodeProdukTidakValid,
    MarginTidakMemenuhi,
    NamaProdukTidakValid,
    StokProdukTidakValid,
    StokTidakCukup,
)
from src.model.penerjemah_galat_kios import terjemahkan_galat_kios


@pytest.mark.parametrize(
    ("galat", "pesan"),
    [
        (
            KodeProdukTidakValid("kode kosong"),
            "Kode produk tidak boleh kosong atau tidak valid.",
        ),
        (
            NamaProdukTidakValid("nama kosong"),
            "Nama produk tidak boleh kosong atau tidak valid.",
        ),
        (
            BarisPendataanRusak("format salah"),
            "Format data produk rusak. Periksa kembali lima kolom data.",
        ),
        (
            HargaProdukTidakValid("harga salah"),
            "Harga produk harus berupa bilangan bulat yang valid.",
        ),
        (
            StokProdukTidakValid("stok negatif"),
            "Stok produk tidak boleh bernilai negatif.",
        ),
        (
            MarginTidakMemenuhi("margin kurang"),
            "Harga jual belum memenuhi margin keuntungan minimum.",
        ),
        (
            StokTidakCukup("stok kurang"),
            "Stok produk tidak mencukupi permintaan.",
        ),
        (
            KiosError("galat umum"),
            "Terjadi kesalahan dalam pengelolaan Kios.",
        ),
    ],
)
def test_menerjemahkan_galat(
    galat: KiosError,
    pesan: str,
) -> None:
    assert terjemahkan_galat_kios(galat) == pesan
