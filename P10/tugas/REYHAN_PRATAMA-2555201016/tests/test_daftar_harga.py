
"""Menyusun daftar harga berbagai jenis barang sewaan."""

from src.model.galat import DataTidakValid, HariTidakValid
from src.model.sewaan import Sewaan


class DaftarHarga:
    """Menyusun daftar harga berbagai jenis barang sewaan."""

    def __init__(self, alat: list[Sewaan]) -> None:
        if not alat:
            raise DataTidakValid(
                "Daftar harga tidak dapat disusun dari daftar kosong"
            )
        self._alat = list(alat)

    @property
    def jumlah_alat(self) -> int:
        return len(self._alat)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        self._validasi_hari(jumlah_hari)
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._alat
        ]

    def termurah(self, jumlah_hari: int) -> Sewaan:
        self._validasi_hari(jumlah_hari)
        return min(
            self._alat,
            key=lambda alat: alat.biaya_sewa(jumlah_hari),
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        self._validasi_hari(jumlah_hari)
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat in self._alat
        )

    @staticmethod
    def _validasi_hari(jumlah_hari: int) -> None:
        if jumlah_hari <= 0:
            raise HariTidakValid("Jumlah hari sewa minimal 1")
