"""Penyusun laporan penghasilan pegawai secara polimorfik."""

from src.model.pegawai import Pegawai


class PenyusunLaporan:
    """Menyusun laporan dari berbagai jenis pegawai."""

    def __init__(self, pegawai: list[Pegawai]) -> None:
        if not pegawai:
            raise ValueError("Laporan tidak dapat dibuat dari daftar kosong.")

        self._pegawai = list(pegawai)

    @property
    def jumlah_pegawai(self) -> int:
        """Mengembalikan jumlah pegawai."""
        return len(self._pegawai)

    def rekap_penghasilan(
        self,
        jumlah_bulan: int,
    ) -> list[tuple[str, int]]:
        """Membuat rekap penghasilan seluruh pegawai."""
        return [
            (pegawai.nama, pegawai.hitung_penghasilan(jumlah_bulan))
            for pegawai in self._pegawai
        ]

    def tertinggi(self, jumlah_bulan: int) -> Pegawai:
        """Mencari pegawai dengan penghasilan tertinggi."""
        return max(
            self._pegawai,
            key=lambda pegawai: pegawai.hitung_penghasilan(jumlah_bulan),
        )

    def terendah(self, jumlah_bulan: int) -> Pegawai:
        """Mencari pegawai dengan penghasilan terendah."""
        return min(
            self._pegawai,
            key=lambda pegawai: pegawai.hitung_penghasilan(jumlah_bulan),
        )

    def total_penghasilan(self, jumlah_bulan: int) -> int:
        """Menghitung total penghasilan seluruh pegawai."""
        return sum(
            pegawai.hitung_penghasilan(jumlah_bulan)
            for pegawai in self._pegawai
        )