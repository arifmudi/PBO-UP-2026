"""Pengujian untuk PenyusunLaporan dan perintah asing."""

import pytest

from src.model.pegawai import Pegawai
from src.model.pegawai_tetap import PegawaiTetap
from src.model.pegawai_harian import PegawaiHarian
from src.model.pegawai_kontrak import PegawaiKontrak
from src.model.penyusun_laporan import PenyusunLaporan
from src.ui.perintah_konsol import PerintahKonsol

@pytest.fixture
def daftar_pegawai() -> list[Pegawai]:
    """Menyediakan beberapa jenis pegawai."""
    return [
        PegawaiTetap("PG001", "Andi", 3_000_000, 500_000),
        PegawaiHarian("PG002", "Budi", 100_000, 150_000),
        PegawaiKontrak("PG003", "Citra", 2_500_000, "KTR-001"),
    ]

@pytest.fixture
def laporan(daftar_pegawai: list[Pegawai]) -> PenyusunLaporan:
    """Menyediakan penyusun laporan."""
    return PenyusunLaporan(daftar_pegawai)

@pytest.fixture
def konsol(laporan: PenyusunLaporan) -> PerintahKonsol:
    """Menyediakan penerjemah perintah konsol."""
    return PerintahKonsol(laporan)

def test_rekap_penghasilan(laporan: PenyusunLaporan) -> None:
    assert laporan.rekap_penghasilan(1) == [
        ("Andi", 3_500_000),
        ("Budi", 3_300_000),
        ("Citra", 5_000_000),
    ]

def test_tertinggi(laporan: PenyusunLaporan) -> None:
    assert laporan.tertinggi(1).nama == "Citra"

def test_terendah(laporan: PenyusunLaporan) -> None:
    assert laporan.terendah(1).nama == "Budi"

def test_total_penghasilan(laporan: PenyusunLaporan) -> None:
    assert laporan.total_penghasilan(1) == 11_800_000

def test_jumlah_pegawai(laporan: PenyusunLaporan) -> None:
    assert laporan.jumlah_pegawai == 3

def test_daftar_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        PenyusunLaporan([])

def test_rekap_dengan_dua_bulan(laporan: PenyusunLaporan) -> None:
    assert laporan.rekap_penghasilan(2) == [
        ("Andi", 7_000_000),
        ("Budi", 6_600_000),
        ("Citra", 5_000_000),
    ]

def test_total_dengan_dua_bulan(laporan: PenyusunLaporan) -> None:
    assert laporan.total_penghasilan(2) == 18_600_000

def test_tertinggi_dengan_dua_bulan(laporan: PenyusunLaporan) -> None:
    assert laporan.tertinggi(2).nama == "Andi"

def test_terendah_dengan_dua_bulan(laporan: PenyusunLaporan) -> None:
    assert laporan.terendah(2).nama == "Citra"

def test_daftar_pegawai_disalin(
    daftar_pegawai: list[Pegawai],
) -> None:
    laporan = PenyusunLaporan(daftar_pegawai)
    daftar_pegawai.clear()

    assert laporan.jumlah_pegawai == 3

def test_pegawai_keempat_dapat_diproses() -> None:
    class PegawaiMagang:
        """Jenis pegawai keempat yang dibuat dalam pengujian."""

        def __init__(self, nama: str, penghasilan: int) -> None:
            self._nama = nama
            self._penghasilan = penghasilan

        @property
        def nama(self) -> str:
            """Mengembalikan nama pegawai magang."""
            return self._nama

        def hitung_penghasilan(self, jumlah_bulan: int) -> int:
            return self._penghasilan * jumlah_bulan

    pegawai: list[Pegawai] = [
        PegawaiTetap("PG010", "Dina", 3_000_000, 500_000),
        PegawaiMagang("Eka", 1_000_000),  # type: ignore[list-item]
    ]

    laporan = PenyusunLaporan(pegawai)

    assert laporan.rekap_penghasilan(1) == [
        ("Dina", 3_500_000),
        ("Eka", 1_000_000),
    ]
    assert laporan.total_penghasilan(1) == 4_500_000
    assert laporan.tertinggi(1).nama == "Dina"
    assert laporan.terendah(1).nama == "Eka"

def test_rekap_tidak_mengubah_daftar(
    laporan: PenyusunLaporan,
) -> None:
    laporan.rekap_penghasilan(1)
    assert laporan.jumlah_pegawai == 3

def test_total_tiga_bulan(laporan: PenyusunLaporan) -> None:
    assert laporan.total_penghasilan(3) == 27_900_000

def test_perintah_asing_cetak_ditolak(konsol: PerintahKonsol) -> None:
    assert "tidak dikenal" in konsol.jalankan("cetak")

def test_perintah_asing_keluar_ditolak(konsol: PerintahKonsol) -> None:
    assert "tidak dikenal" in konsol.jalankan("keluar")

def test_perintah_asing_simpan_ditolak(konsol: PerintahKonsol) -> None:
    assert "tidak dikenal" in konsol.jalankan("simpan")

def test_perintah_asing_edit_ditolak(konsol: PerintahKonsol) -> None:
    assert "tidak dikenal" in konsol.jalankan("edit")

def test_perintah_asing_hapus_semua_ditolak(
    konsol: PerintahKonsol,
) -> None:
    assert "tidak dikenal" in konsol.jalankan("hapus semua")

def test_perintah_bulan_nol_ditolak(konsol: PerintahKonsol) -> None:
    assert "tidak valid" in konsol.jalankan("total 0")