
import pytest
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    AturanUsahaDilanggar,
)
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor


def test_status_awal_sewa_adalah_dipesan() -> None:
    sewa = Sewa("SW-01")

    assert sewa.status == StatusSewa.DIPESAN


def test_status_sewa_dapat_diubah() -> None:
    sewa = Sewa("SW-01")

    sewa.ubah_status(StatusSewa.SELESAI)

    assert sewa.status == StatusSewa.SELESAI


def test_status_sewa_yang_tidak_valid_ditolak() -> None:
    with pytest.raises(ValueError):
        StatusSewa("seleai")


def test_sewa_selesai_tidak_dapat_ditambah_alat() -> None:
    sewa = Sewa("SW-01")
    traktor = Traktor("TR-01", "Traktor", 150_000, 8)

    sewa.ubah_status(StatusSewa.SELESAI)

    with pytest.raises(AturanUsahaDilanggar):
        sewa.tambah_alat(traktor, 2)


def test_alat_yang_sama_tidak_boleh_ditambahkan_dua_kali() -> None:
    sewa = Sewa("SW-01")
    traktor = Traktor("TR-01", "Traktor", 150_000, 8)

    sewa.tambah_alat(traktor, 2)

    with pytest.raises(AlatSudahAdaDalamSewa):
        sewa.tambah_alat(traktor, 3)

    assert sewa.jumlah_alat == 1


def test_transaksi_mengembalikan_data_jika_terjadi_gagal() -> None:
    sewa = Sewa("SW-01")
    traktor = Traktor("TR-01", "Traktor", 150_000, 8)

    with pytest.raises(AlatSudahAdaDalamSewa), sewa.transaksi() as transaksi:
        transaksi.tambah_alat(traktor, 2)
        transaksi.tambah_alat(traktor, 3)

    assert sewa.jumlah_alat == 0


def test_transaksi_berhasil_menyimpan_perubahan() -> None:
    sewa = Sewa("SW-01")
    traktor = Traktor("TR-01", "Traktor", 150_000, 8)

    with sewa.transaksi() as transaksi:
        transaksi.tambah_alat(traktor, 2)

    assert sewa.jumlah_alat == 1
