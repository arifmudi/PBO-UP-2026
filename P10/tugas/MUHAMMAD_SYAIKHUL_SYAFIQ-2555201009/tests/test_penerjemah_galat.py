
"""Pengujian penerjemah exception."""

from src.model.galat import (
    AturanUsahaDilanggar,
    DataTidakValid,
    SipalaError,
    TarifTidakValid,
    TransaksiTerkunci,
)
from src.ui.penerjemah_galat import terjemahkan_galat


def test_tarif_tidak_valid_diterjemahkan_secara_khusus() -> None:
    galat = TarifTidakValid("tarif tidak wajar")
    assert terjemahkan_galat(galat) == (
        "Tarif tidak wajar. Silakan periksa kembali angkanya."
    )


def test_transaksi_terkunci_diterjemahkan_secara_khusus() -> None:
    galat = TransaksiTerkunci("transaksi selesai")
    assert terjemahkan_galat(galat) == (
        "Transaksi ini sudah ditutup dan tidak dapat diubah."
    )


def test_data_tidak_valid_diterjemahkan() -> None:
    galat = DataTidakValid("data salah")
    assert terjemahkan_galat(galat) == (
        "Ada masukan yang tidak sah. Silakan ketik ulang."
    )


def test_pelanggaran_aturan_usaha_diterjemahkan() -> None:
    galat = AturanUsahaDilanggar("aturan dilanggar")
    assert terjemahkan_galat(galat) == (
        "Tindakan itu tidak diizinkan menurut aturan UPJA."
    )


def test_sipala_error_umum_diterjemahkan() -> None:
    galat = SipalaError("kesalahan umum")
    assert terjemahkan_galat(galat) == (
        "Terjadi kesalahan pada sistem. Hubungi pengurus."
    )
