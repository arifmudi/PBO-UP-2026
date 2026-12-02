
import pytest
from src.laporan.penyusun_laporan import PenyusunLaporan
from src.model.pegawai_harian import PegawaiHarian
from src.model.pegawai_kontrak import PegawaiKontrak
from src.model.pegawai_tetap import PegawaiTetap


def buat_laporan() -> PenyusunLaporan:
    pegawai = [
        PegawaiHarian("Budi", 100000, 20),
        PegawaiKontrak("Andi", 2500000, 500000),
        PegawaiTetap("Siti", 4000000, 750000),
    ]
    return PenyusunLaporan(pegawai)


def test_rekap_penghasilan() -> None:
    laporan = buat_laporan()
    assert laporan.rekap_penghasilan() == [
        ("Budi", 2000000),
        ("Andi", 3000000),
        ("Siti", 4750000),
    ]


def test_penghasilan_tertinggi() -> None:
    assert buat_laporan().penghasilan_tertinggi() == ("Siti", 4750000)


def test_penghasilan_terendah() -> None:
    assert buat_laporan().penghasilan_terendah() == ("Budi", 2000000)


def test_total_penghasilan() -> None:
    assert buat_laporan().total_penghasilan() == 9750000


def test_pegawai_jenis_baru_tanpa_pewarisan() -> None:
    class PegawaiLepas:
        nama = "Reyhan"

        def hitung_penghasilan(self) -> int:
            return 3500000

    laporan = PenyusunLaporan([PegawaiLepas()])
    assert laporan.rekap_penghasilan() == [("Reyhan", 3500000)]
    assert laporan.total_penghasilan() == 3500000


def test_daftar_pegawai_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        PenyusunLaporan([])


def test_laporan_menerima_satu_pegawai() -> None:
    laporan = PenyusunLaporan([PegawaiHarian("Budi", 100000, 10)])
    assert laporan.rekap_penghasilan() == [("Budi", 1000000)]


def test_laporan_menerima_tuple_pegawai() -> None:
    pegawai = (
        PegawaiHarian("Budi", 100000, 10),
        PegawaiKontrak("Andi", 2000000, 500000),
    )
    laporan = PenyusunLaporan(pegawai)
    assert laporan.total_penghasilan() == 3500000


def test_daftar_pegawai_mengembalikan_salinan() -> None:
    laporan = buat_laporan()
    daftar = laporan.daftar_pegawai
    daftar.clear()
    assert len(laporan.daftar_pegawai) == 3


def test_daftar_awal_tidak_berubah() -> None:
    pegawai = [PegawaiHarian("Budi", 100000, 10)]
    laporan = PenyusunLaporan(pegawai)
    pegawai.append(PegawaiTetap("Siti", 3000000, 500000))
    assert len(laporan.daftar_pegawai) == 1


def test_penghasilan_tertinggi_dengan_satu_pegawai() -> None:
    laporan = PenyusunLaporan([PegawaiKontrak("Andi", 2000000, 500000)])
    assert laporan.penghasilan_tertinggi() == ("Andi", 2500000)


def test_penghasilan_terendah_dengan_satu_pegawai() -> None:
    laporan = PenyusunLaporan([PegawaiKontrak("Andi", 2000000, 500000)])
    assert laporan.penghasilan_terendah() == ("Andi", 2500000)


def test_duck_typing_menerima_jenis_pegawai_baru() -> None:
    class PegawaiMagang:
        nama = "Dina"

        def hitung_penghasilan(self) -> int:
            return 1500000

    laporan = PenyusunLaporan([PegawaiMagang()])
    assert laporan.rekap_penghasilan() == [("Dina", 1500000)]
