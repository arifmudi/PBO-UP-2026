
"""Model produk untuk UMKM Kios di Bangkinang."""

from typing import Final

from src.model.kios_exception import (
    BarisPendataanRusak,
    HargaProdukTidakValid,
    KodeProdukTidakValid,
    MarginTidakMemenuhi,
    NamaProdukTidakValid,
    StokProdukTidakValid,
)


class Kios:
    """Satu produk hasil pertanian yang dijual oleh kios."""

    MARGIN_MINIMUM_PERSEN: Final[int] = 10
    HARGA_MINIMUM: Final[int] = 1
    STOK_MINIMUM: Final[int] = 0
    JUMLAH_KOLOM_DATA: Final[int] = 5

    _jumlah_terdaftar: int = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        harga_modal: int,
        harga_jual: int,
        stok: int = 0,
    ) -> None:
        """Mendaftarkan satu produk baru."""
        if not kode.strip():
            raise KodeProdukTidakValid(
                "kode produk tidak boleh kosong"
            )

        if not nama.strip():
            raise NamaProdukTidakValid(
                "nama produk tidak boleh kosong"
            )

        if harga_modal < self.HARGA_MINIMUM:
            raise HargaProdukTidakValid(
                "harga modal harus lebih dari nol"
            )

        if harga_jual < self.HARGA_MINIMUM:
            raise HargaProdukTidakValid(
                "harga jual harus lebih dari nol"
            )

        if not self.harga_wajar(harga_modal, harga_jual):
            raise MarginTidakMemenuhi(
                "harga jual belum memenuhi margin minimum"
            )

        if stok < self.STOK_MINIMUM:
            raise StokProdukTidakValid(
                "stok tidak boleh negatif"
            )

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._harga_modal = harga_modal
        self._harga_jual = harga_jual
        self._stok = stok

        Kios._jumlah_terdaftar += 1

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah produk yang berhasil didaftarkan."""
        return cls._jumlah_terdaftar

    @classmethod
    def dari_baris(cls, baris: str) -> Kios:
        """Membuat produk dari teks kode;nama;modal;jual;stok."""
        bagian = [item.strip() for item in baris.split(";")]

        if len(bagian) != cls.JUMLAH_KOLOM_DATA:
            raise BarisPendataanRusak(
                "baris harus berisi kode;nama;modal;jual;stok"
            )

        kode, nama, modal_teks, jual_teks, stok_teks = bagian

        try:
            harga_modal = int(modal_teks)
            harga_jual = int(jual_teks)
            stok = int(stok_teks)
        except ValueError as exc:
            raise HargaProdukTidakValid(
                "harga dan stok harus berupa bilangan bulat"
            ) from exc

        return cls(kode, nama, harga_modal, harga_jual, stok)

    @staticmethod
    def harga_wajar(
        harga_modal: int,
        harga_jual: int,
    ) -> bool:
        """Memeriksa margin harga produk."""
        if (
            harga_modal < Kios.HARGA_MINIMUM
            or harga_jual < Kios.HARGA_MINIMUM
        ):
            return False

        return (
            harga_jual * 100
            >= harga_modal * (100 + Kios.MARGIN_MINIMUM_PERSEN)
        )

    def format_daftar(self) -> str:
        """Menghasilkan satu baris daftar produk."""
        return (
            f"{self._kode:<8} "
            f"{self._nama:<20} "
            f"Modal Rp{self._harga_modal:>10,} "
            f"Jual Rp{self._harga_jual:>10,} "
            f"Stok {self._stok:>5}"
        ).replace(",", ".")

    def ringkasan(self) -> str:
        """Menghasilkan informasi singkat tentang produk."""
        return (
            f"{self._nama}: harga jual Rp"
            f"{self._harga_jual:,}".replace(",", ".")
            + f", stok {self._stok}"
        )
