"""Hierarki pegawai untuk laporan penghasilan."""

from abc import ABC, abstractmethod


class Pegawai(ABC):
    """Kelas dasar pegawai."""

    def __init__(self, nama: str) -> None:
        if not nama.strip():
            raise ValueError("nama pegawai tidak boleh kosong")
        self._nama = nama

    @property
    def nama(self) -> str:
        return self._nama

    @abstractmethod
    def penghasilan(self) -> int:
        """Menghitung penghasilan pegawai."""


class PegawaiTetap(Pegawai):
    """Pegawai dengan gaji bulanan."""

    def __init__(self, nama: str, gaji_bulanan: int) -> None:
        super().__init__(nama)
        if gaji_bulanan < 0:
            raise ValueError("gaji tidak boleh negatif")
        self._gaji_bulanan = gaji_bulanan

    @property
    def gaji_bulanan(self) -> int:
        return self._gaji_bulanan

    def penghasilan(self) -> int:
        return self._gaji_bulanan


class PegawaiKontrak(Pegawai):
    """Pegawai dengan upah berdasarkan hari kerja."""

    def __init__(self, nama: str, upah_harian: int, hari_kerja: int) -> None:
        super().__init__(nama)
        if upah_harian < 0 or hari_kerja < 0:
            raise ValueError("upah dan hari kerja tidak boleh negatif")
        self._upah_harian = upah_harian
        self._hari_kerja = hari_kerja

    @property
    def upah_harian(self) -> int:
        return self._upah_harian

    @property
    def hari_kerja(self) -> int:
        return self._hari_kerja

    def penghasilan(self) -> int:
        return self._upah_harian * self._hari_kerja


class PegawaiLepas(Pegawai):
    """Pegawai dengan penghasilan berdasarkan jumlah proyek."""

    def __init__(self, nama: str, tarif_proyek: int, jumlah_proyek: int) -> None:
        super().__init__(nama)
        if tarif_proyek < 0 or jumlah_proyek < 0:
            raise ValueError("tarif dan jumlah proyek tidak boleh negatif")
        self._tarif_proyek = tarif_proyek
        self._jumlah_proyek = jumlah_proyek

    @property
    def tarif_proyek(self) -> int:
        return self._tarif_proyek

    @property
    def jumlah_proyek(self) -> int:
        return self._jumlah_proyek

    def penghasilan(self) -> int:
        return self._tarif_proyek * self._jumlah_proyek
