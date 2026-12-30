from typing import Final


class Kios:
    """Kios UMKM yang menjual produk hasil pertanian."""

    MARGIN_MINIMUM: Final[float] = 10.0
    STOK_MINIMUM: Final[int] = 0
    PEMISAH_BARIS: Final[str] = ";"
    JUMLAH_KOLOM_DATA: Final[int] = 4

    _jumlah_produk: int = 0

    def __init__(
        self,
        nama_produk: str,
        stok: int,
        harga_modal: int,
        harga_jual: int,
    ) -> None:
        if not nama_produk.strip():
            raise ValueError("Nama produk tidak boleh kosong.")
        if stok < self.STOK_MINIMUM:
            raise ValueError("Stok tidak boleh negatif.")
        if harga_modal <= 0:
            raise ValueError("Harga modal harus lebih dari nol.")
        if not Kios.harga_jual_wajar(harga_modal, harga_jual):
            raise ValueError("Harga jual tidak memenuhi margin minimum.")

        self._nama_produk = nama_produk
        self._stok = stok
        self._harga_modal = harga_modal
        self._harga_jual = harga_jual

        Kios._jumlah_produk += 1

    @classmethod
    def jumlah_produk(cls) -> int:
        return cls._jumlah_produk

    @classmethod
    def dari_baris(cls, baris: str) -> Kios:
        bagian = baris.strip().split(cls.PEMISAH_BARIS)
        if len(bagian) != cls.JUMLAH_KOLOM_DATA:
            raise ValueError("Data produk harus terdiri dari 4 bagian.")

        try:
            return cls(
                bagian[0].strip(),
                int(bagian[1]),
                int(bagian[2]),
                int(bagian[3]),
            )
        except ValueError as error:
            raise ValueError("Data produk tidak valid.") from error

    @staticmethod
    def harga_jual_wajar(harga_modal: int, harga_jual: int) -> bool:
        if harga_modal <= 0 or harga_jual <= 0:
            return False

        harga_minimum = harga_modal * (
            1 + Kios.MARGIN_MINIMUM / 100
        )
        return harga_jual >= harga_minimum

    @property
    def nama_produk(self) -> str:
        return self._nama_produk

    @property
    def stok(self) -> int:
        return self._stok

    @property
    def harga_modal(self) -> int:
        return self._harga_modal

    @property
    def harga_jual(self) -> int:
        return self._harga_jual

    def tampilkan(self) -> str:
        return (
            f"{self.nama_produk:<20}"
            f"{self.stok:>8}"
            f"{self.harga_jual:>15,}"
        )
