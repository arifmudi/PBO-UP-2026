
from types import TracebackType
from typing import Literal

from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.exception import (
    AlatSudahAdaDalamSewa,
    BatasAlatTerlampaui,
    DataTidakValid,
    TransaksiTerkunci,
)
from src.model.penyewa import Penyewa
from src.model.status_sewa import StatusSewa


class Sewa:
    """Satu transaksi penyewaan seorang penyewa dan alatnya."""

    BATAS_ALAT_PER_SEWA: int = 10

    def __init__(self, nomor: str, penyewa: Penyewa) -> None:
        if not nomor.strip():
            raise DataTidakValid("nomor sewa tidak boleh kosong")

        self._nomor = nomor
        self._penyewa = penyewa
        self._baris: list[BarisSewa] = []
        self._status = StatusSewa.DIPESAN
        self._cadangan_baris: list[BarisSewa] | None = None

    def __enter__(self) -> "Sewa":
        """Menyimpan kondisi daftar alat sebelum transaksi berlangsung."""
        self._cadangan_baris = list(self._baris)
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> Literal[False]:
        """Mengembalikan daftar alat jika terjadi kesalahan."""
        if exc_type is not None and self._cadangan_baris is not None:
            self._baris = self._cadangan_baris

        self._cadangan_baris = None
        return False

    @property
    def nomor(self) -> str:
        return self._nomor

    @property
    def penyewa(self) -> Penyewa:
        return self._penyewa

    @property
    def status(self) -> StatusSewa:
        return self._status

    @status.setter
    def status(self, nilai: StatusSewa) -> None:
        if not isinstance(nilai, StatusSewa):
            raise DataTidakValid("status harus menggunakan StatusSewa")
        self._status = nilai

    @property
    def baris(self) -> tuple[BarisSewa, ...]:
        """Mengembalikan daftar baris sewa dalam bentuk tuple."""
        return tuple(self._baris)

    def tambah_alat(self, alat: AlatTani, jumlah_hari: int) -> None:
        if not self._status.boleh_diubah():
            raise TransaksiTerkunci(
                "Transaksi tidak dapat diubah karena statusnya "
                f"{self._status.value}."
            )

        if len(self._baris) >= self.BATAS_ALAT_PER_SEWA:
            raise BatasAlatTerlampaui(
                "Jumlah alat yang disewa telah mencapai batas maksimum"
            )

        for baris in self._baris:
            if baris.kode_alat == alat.kode:
                raise AlatSudahAdaDalamSewa(
                    f"alat {alat.kode} sudah ada dalam transaksi ini"
                )

        self._baris.append(BarisSewa(alat, jumlah_hari))
