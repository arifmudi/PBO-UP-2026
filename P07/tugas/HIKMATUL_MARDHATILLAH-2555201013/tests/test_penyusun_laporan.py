"""Pengujian penyusunan laporan penyewaan alat tani."""

import pytest
from src.model.penyusun_laporan import PenyusunLaporanAlatTani
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def test_susun_laporan() -> None:
    daftar = [
        Traktor("T01", "Traktor", 150_000, 10),
        PompaAir("P01", "Pompa Air", 75_000, 600),
        Perontok("R01", "Mesin Perontok", 200_000),
    ]

    laporan = PenyusunLaporanAlatTani(daftar).susun_laporan(3)

    assert "LAPORAN PENYEWAAN ALAT TANI" in laporan
    assert "Traktor" in laporan
    assert "Pompa Air" in laporan
    assert "Mesin Perontok" in laporan
    assert "TOTAL BIAYA: Rp1.953.000" in laporan


def test_daftar_kosong_ditolak() -> None:
    with pytest.raises(ValueError, match="daftar alat tidak boleh kosong"):
        PenyusunLaporanAlatTani([])


def test_jumlah_hari_nol_ditolak() -> None:
    alat = [Traktor("T01", "Traktor", 150_000, 10)]
    laporan = PenyusunLaporanAlatTani(alat)

    with pytest.raises(ValueError, match="jumlah hari harus lebih dari nol"):
        laporan.susun_laporan(0)


