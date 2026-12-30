"""Menyusun laporan penghasilan pegawai dan penyewaan alat tani."""

from collections.abc import Sequence

from src.model.alat_tani import AlatTani
from src.model.pegawai import Pegawai


class PenyusunLaporan:
    """Menyusun rekap penghasilan berbagai jenis pegawai."""

    def __init__(self, daftar_pegawai: Sequence[Pegawai]) -> None:
        if not daftar_pegawai:
            raise ValueError("daftar pegawai tidak boleh kosong")
        self._daftar_pegawai = list(daftar_pegawai)

    def rekap_penghasilan(self) -> list[tuple[str, int]]:
        """Mengembalikan nama dan penghasilan setiap pegawai."""
        return [
            (pegawai.nama, pegawai.penghasilan())
            for pegawai in self._daftar_pegawai
        ]

    def tertinggi(self) -> Pegawai:
        """Mengembalikan pegawai dengan penghasilan tertinggi."""
        return max(self._daftar_pegawai, key=lambda pegawai: pegawai.penghasilan())

    def terendah(self) -> Pegawai:
        """Mengembalikan pegawai dengan penghasilan terendah."""
        return min(self._daftar_pegawai, key=lambda pegawai: pegawai.penghasilan())

    def total_penghasilan(self) -> int:
        """Menghitung total penghasilan seluruh pegawai."""
        return sum(pegawai.penghasilan() for pegawai in self._daftar_pegawai)

    def total(self) -> int:
        """Alias untuk total_penghasilan."""
        return self.total_penghasilan()


class PenyusunLaporanAlatTani:
    """Menyusun laporan biaya sewa alat tani."""

    def __init__(self, daftar_alat: Sequence[AlatTani]) -> None:
        if not daftar_alat:
            raise ValueError("daftar alat tidak boleh kosong")
        self._daftar_alat = list(daftar_alat)

    def susun_laporan(self, jumlah_hari: int) -> str:
        """Menyusun laporan biaya penyewaan."""
        if jumlah_hari <= 0:
            raise ValueError("jumlah hari harus lebih dari nol")

        baris = [
            "=== LAPORAN PENYEWAAN ALAT TANI ===",
            f"Lama sewa: {jumlah_hari} hari",
            "",
        ]
        total = 0
        for nomor, alat in enumerate(self._daftar_alat, start=1):
            biaya = alat.biaya_sewa(jumlah_hari)
            total += biaya
            baris.append(f"{nomor}. {alat.keterangan()}")
            baris.append(f"   Biaya sewa: {AlatTani.format_rupiah(biaya)}")
        baris.extend(["", f"TOTAL BIAYA: {AlatTani.format_rupiah(total)}"])
        return "\n".join(baris)
