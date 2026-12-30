
"""Context manager untuk transaksi produk Kios."""

from types import TracebackType
from typing import Literal

from src.model.kios import Kios


class TransaksiKios:
    """Menjamin seluruh perubahan produk dibatalkan jika transaksi gagal."""

    def __init__(self, produk: list[Kios]) -> None:
        self._produk = produk
        self._daftar_awal: list[Kios] = []
        self._cadangan: list[tuple[str, str, int, int, int]] = []
        self._jumlah_awal = 0

    @property
    def produk(self) -> list[Kios]:
        """Mengembalikan daftar produk dalam transaksi."""
        return self._produk

    def __enter__(self) -> TransaksiKios:
        """Menyimpan kondisi awal seluruh produk."""
        self._daftar_awal = self._produk.copy()

        self._cadangan = [
            (
                item._kode,
                item._nama,
                item._harga_modal,
                item._harga_jual,
                item._stok,
            )
            for item in self._daftar_awal
        ]

        self._jumlah_awal = Kios._jumlah_terdaftar

        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> Literal[False]:
        """Memulihkan kondisi awal jika terjadi galat."""
        if exc_type is not None:
            self._produk[:] = self._daftar_awal

            for item, cadangan in zip(
                self._daftar_awal,
                self._cadangan,
                strict=True,
            ):
                (
                    item._kode,
                    item._nama,
                    item._harga_modal,
                    item._harga_jual,
                    item._stok,
                ) = cadangan

            Kios._jumlah_terdaftar = self._jumlah_awal

            if exc_value is not None:
                raise exc_value.with_traceback(traceback)

        return False
