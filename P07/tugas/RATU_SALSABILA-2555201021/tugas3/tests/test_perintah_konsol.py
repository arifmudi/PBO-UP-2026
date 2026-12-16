"""Pengujian untuk penerjemah perintah konsol."""

import pytest

from src.model.pegawai import Pegawai
from src.model.pegawai_tetap import PegawaiTetap
from src.model.pegawai_harian import PegawaiHarian
from src.model.pegawai_kontrak import PegawaiKontrak
from src.model.penyusun_laporan import PenyusunLaporan
from src.ui.perintah_konsol import PerintahKonsol


@pytest.fixture
def konsol() -> PerintahKonsol:
    """Menyediakan penerjemah perintah dengan tiga jenis pegawai."""
    pegawai: list[Pegawai] = [
        PegawaiTetap("PG001", "Andi", 3_000_000, 500_000),
        PegawaiHarian("PG002", "Budi", 100_000, 150_000),
        PegawaiKontrak("PG003", "Citra", 2_500_000, "KTR-001"),
    ]
    return PerintahKonsol(PenyusunLaporan(pegawai))


def test_perintah_bantuan(konsol: PerintahKonsol) -> None:
    assert "rekap" in konsol.jalankan("bantuan")


def test_perintah_tanda_tanya(konsol: PerintahKonsol) -> None:
    assert konsol.jalankan("?") == konsol.jalankan("bantuan")


def test_perintah_kosong(konsol: PerintahKonsol) -> None:
    assert "kosong" in konsol.jalankan("")


def test_perintah_spasi(konsol: PerintahKonsol) -> None:
    assert "kosong" in konsol.jalankan("   ")


def test_perintah_rekap(konsol: PerintahKonsol) -> None:
    hasil = konsol.jalankan("rekap 1")
    assert "Andi" in hasil
    assert "Budi" in hasil
    assert "Citra" in hasil


def test_perintah_tertinggi(konsol: PerintahKonsol) -> None:
    assert "Citra" in konsol.jalankan("tertinggi 1")


def test_perintah_terendah(konsol: PerintahKonsol) -> None:
    assert "Budi" in konsol.jalankan("terendah 1")


def test_perintah_total(konsol: PerintahKonsol) -> None:
    assert "11.800.000" in konsol.jalankan("total 1")


def test_perintah_tidak_dikenal(konsol: PerintahKonsol) -> None:
    assert "tidak dikenal" in konsol.jalankan("hapus")


def test_perintah_asing_cetak(konsol: PerintahKonsol) -> None:
    assert "tidak dikenal" in konsol.jalankan("cetak")


def test_perintah_asing_keluar(konsol: PerintahKonsol) -> None:
    assert "tidak dikenal" in konsol.jalankan("keluar")


def test_perintah_asing_simpan(konsol: PerintahKonsol) -> None:
    assert "tidak dikenal" in konsol.jalankan("simpan")


def test_perintah_asing_edit(konsol: PerintahKonsol) -> None:
    assert "tidak dikenal" in konsol.jalankan("edit")


def test_perintah_asing_hapus_semua(konsol: PerintahKonsol) -> None:
    assert "tidak dikenal" in konsol.jalankan("hapus semua")


def test_bulan_nol_ditolak(konsol: PerintahKonsol) -> None:
    assert "tidak valid" in konsol.jalankan("total 0")


def test_bulan_teks_ditolak(konsol: PerintahKonsol) -> None:
    assert "tidak valid" in konsol.jalankan("total dua")


def test_format_perintah_salah(konsol: PerintahKonsol) -> None:
    assert "tidak dikenal" in konsol.jalankan("rekap 1 tambahan")


def test_perintah_tidak_mengubah_laporan(
    konsol: PerintahKonsol,
) -> None:
    hasil_pertama = konsol.jalankan("total 1")
    konsol.jalankan("cetak")
    hasil_kedua = konsol.jalankan("total 1")

    assert hasil_pertama == hasil_kedua