
"""Model transaksi penyewaan alat pertanian."""

from collections.abc import Iterator
from contextlib import contextmanager

from src.model.galat import (
    AlatSudahAdaDalamSewa,
    BatasAlatTerlampaui,
    DataTidakValid,
    HariTidakValid,
    TransaksiTerkunci,
)
from src.model.sewaan import Sewaan
from src.model.status_sewa import StatusSewa


class Sewa:
    """Mewakili transaksi penyewaan alat pertanian."""

    BATAS_ALAT_PER_SEWA = 10

    def __init__(self, kode: str) -> None:
        if not kode.strip():
            raise DataTidakValid("Kode sewa tidak boleh kosong")

        self._kode = kode
        self._status = StatusSewa.DIPESAN
        self._daftar_alat: list[tuple[Sewaan, int]] = []

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def status(self) -> StatusSewa:
        return self._status

    def ubah_status(self, status: StatusSewa) -> None:
        if not isinstance(status, StatusSewa):
            raise TypeError("Status harus menggunakan StatusSewa")

        if not self._status.boleh_diubah():
            raise TransaksiTerkunci(
                f"Transaksi berstatus {self._status.value} tidak dapat diubah"
            )

        self._status = status

    def tambah_alat(self, alat: Sewaan, jumlah_hari: int) -> None:
        if not self._status.boleh_diubah():
            raise TransaksiTerkunci(
                f"Transaksi berstatus {self._status.value} "
                "tidak dapat ditambah alat"
            )

        if jumlah_hari <= 0:
            raise HariTidakValid("Jumlah hari sewa minimal 1")

        if any(
            alat_tersimpan.kode == alat.kode
            for alat_tersimpan, _ in self._daftar_alat
        ):
            raise AlatSudahAdaDalamSewa(
                f"Alat {alat.kode} sudah ada dalam transaksi ini"
            )

        if self.jumlah_alat >= self.BATAS_ALAT_PER_SEWA:
            raise BatasAlatTerlampaui(
                f"Maksimal {self.BATAS_ALAT_PER_SEWA} "
                "alat dalam satu transaksi"
            )

        self._daftar_alat.append((alat, jumlah_hari))

    @property
    def jumlah_alat(self) -> int:
        return len(self._daftar_alat)

    def total_biaya(self) -> int:
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat, jumlah_hari in self._daftar_alat
        )

    @contextmanager
    def transaksi(self) -> Iterator[Sewa]:
        """Mengembalikan transaksi ke kondisi semula jika terjadi kegagalan."""
        semula = self._daftar_alat.copy()

        try:
            yield self
        except Exception:
            self._daftar_alat = semula
            raise
