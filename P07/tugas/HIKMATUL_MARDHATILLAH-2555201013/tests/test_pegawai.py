"""Pengujian laporan penghasilan pegawai."""

import pytest
from src.model.pegawai import Pegawai, PegawaiKontrak, PegawaiLepas, PegawaiTetap
from src.model.penyusun_laporan import PenyusunLaporan


@pytest.fixture
def laporan() -> PenyusunLaporan:
    return PenyusunLaporan(
        [
            PegawaiTetap("Ani", 4_000_000),
            PegawaiKontrak("Budi", 150_000, 20),
            PegawaiLepas("Cici", 500_000, 5),
        ]
    )


def test_penghasilan_pegawai_tetap() -> None:
    assert PegawaiTetap("Ani", 4_000_000).penghasilan() == 4_000_000


def test_penghasilan_pegawai_kontrak() -> None:
    assert PegawaiKontrak("Budi", 150_000, 20).penghasilan() == 3_000_000


def test_penghasilan_pegawai_lepas() -> None:
    assert PegawaiLepas("Cici", 500_000, 5).penghasilan() == 2_500_000


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(ValueError, match="nama pegawai"):
        PegawaiTetap("", 3_000_000)


def test_gaji_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        PegawaiTetap("Ani", -1)


def test_upah_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        PegawaiKontrak("Budi", -1, 20)


def test_hari_kerja_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        PegawaiKontrak("Budi", 100_000, -1)


def test_tarif_proyek_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        PegawaiLepas("Cici", -1, 2)


def test_jumlah_proyek_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        PegawaiLepas("Cici", 100_000, -1)


def test_rekap_penghasilan(laporan: PenyusunLaporan) -> None:
    assert laporan.rekap_penghasilan() == [
        ("Ani", 4_000_000),
        ("Budi", 3_000_000),
        ("Cici", 2_500_000),
    ]


def test_penghasilan_tertinggi(laporan: PenyusunLaporan) -> None:
    assert laporan.tertinggi().nama == "Ani"


def test_penghasilan_terendah(laporan: PenyusunLaporan) -> None:
    assert laporan.terendah().nama == "Cici"


def test_total_penghasilan(laporan: PenyusunLaporan) -> None:
    assert laporan.total_penghasilan() == 9_500_000


def test_total_alias(laporan: PenyusunLaporan) -> None:
    assert laporan.total() == 9_500_000


def test_daftar_pegawai_kosong_ditolak() -> None:
    with pytest.raises(ValueError, match="daftar pegawai"):
        PenyusunLaporan([])


def test_pegawai_jenis_baru_tidak_perlu_mengubah_laporan() -> None:
    class PegawaiMagang(Pegawai):
        def penghasilan(self) -> int:
            return 1_750_000

    daftar = PenyusunLaporan(
        [
            PegawaiTetap("Ani", 4_000_000),
            PegawaiMagang("Dodi"),
        ]
    )

    assert daftar.rekap_penghasilan() == [
        ("Ani", 4_000_000),
        ("Dodi", 1_750_000),
    ]
    assert daftar.tertinggi().nama == "Ani"
    assert daftar.terendah().nama == "Dodi"
    assert daftar.total_penghasilan() == 5_750_000
