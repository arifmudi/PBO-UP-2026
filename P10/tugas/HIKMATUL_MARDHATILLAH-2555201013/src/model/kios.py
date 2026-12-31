"""Model domain: produk yang dijual oleh UMKM Kios."""

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Final

from src.model.galat_kios import (
    BarisProdukRusak,
    FormatHargaTidakValid,
    HargaProdukTidakValid,
    KodeProdukTidakValid,
    MarginKeuntunganTidakWajarError,
    NamaProdukTidakValid,
)


class Kios:
    """Mewakili satu produk yang dijual oleh UMKM."""

    HARGA_MINIMUM: Final[int] = 1
    HARGA_MAKSIMUM: Final[int] = 100_000_000
    MARGIN_MINIMUM_PERSEN: Final[int] = 10
    PEMISAH_BARIS: Final[str] = ";"
    JUMLAH_KOLOM_CSV: Final[int] = 4
    VERSI_TUGAS: Final[str] = "p10-tugas4"

    _jumlah_terdaftar: int = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        harga_beli: int,
        harga_jual: int,
    ) -> None:
        if not kode.strip():
            raise KodeProdukTidakValid("kode produk tidak boleh kosong")
        if not nama.strip():
            raise NamaProdukTidakValid("nama produk tidak boleh kosong")
        if not self.harga_dalam_batas(harga_beli):
            raise HargaProdukTidakValid("harga beli berada di luar batas")
        if not self.harga_dalam_batas(harga_jual):
            raise HargaProdukTidakValid("harga jual berada di luar batas")
        if not self.harga_jual_wajar(harga_beli, harga_jual):
            raise MarginKeuntunganTidakWajarError(
                "harga jual tidak memenuhi margin keuntungan minimum"
            )

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._harga_beli = harga_beli
        self._harga_jual = harga_jual

        Kios._jumlah_terdaftar += 1

    @property
    def kode(self) -> str:
        """Kode produk yang tidak dapat diubah."""
        return self._kode

    @property
    def nama(self) -> str:
        """Nama produk yang tidak dapat diubah."""
        return self._nama

    @property
    def harga_beli(self) -> int:
        """Harga beli produk."""
        return self._harga_beli

    @property
    def harga_jual(self) -> int:
        """Harga jual produk."""
        return self._harga_jual

    @staticmethod
    def harga_dalam_batas(nilai: int) -> bool:
        """Memeriksa apakah harga berada dalam batas yang diizinkan."""
        return Kios.HARGA_MINIMUM <= nilai <= Kios.HARGA_MAKSIMUM

    @staticmethod
    def harga_jual_wajar(harga_beli: int, harga_jual: int) -> bool:
        """Memeriksa apakah harga jual memenuhi margin minimum."""
        if not Kios.harga_dalam_batas(harga_beli):
            return False
        if not Kios.harga_dalam_batas(harga_jual):
            return False

        margin = harga_beli * Kios.MARGIN_MINIMUM_PERSEN // 100
        return harga_jual >= harga_beli + margin

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        """Mengubah angka menjadi format rupiah."""
        return "Rp" + f"{nilai:,}".replace(",", ".")

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Mengubah tulisan rupiah menjadi angka."""
        bersih = teks.strip().replace("Rp", "").replace(".", "").replace(" ", "")
        try:
            return int(bersih)
        except ValueError as penyebab:
            raise FormatHargaTidakValid(
                f"format harga tidak dapat dibaca: {teks}"
            ) from penyebab

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah produk yang berhasil didaftarkan."""
        return cls._jumlah_terdaftar

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Kios:
        """Membuat produk dari baris kode;nama;harga_beli;harga_jual."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise BarisProdukRusak(
                f"baris harus berisi 4 bagian, diterima {len(bagian)}"
            )

        kode, nama, harga_beli, harga_jual = bagian

        try:
            beli = cls.baca_rupiah(harga_beli)
            jual = cls.baca_rupiah(harga_jual)
        except FormatHargaTidakValid as penyebab:
            raise BarisProdukRusak("harga pada baris produk tidak valid") from penyebab

        return cls(kode, nama, beli, jual)

    def ubah_harga(self, harga_beli: int, harga_jual: int) -> None:
        """Mengubah harga produk setelah seluruh validasi berhasil."""
        if not self.harga_dalam_batas(harga_beli):
            raise HargaProdukTidakValid("harga beli berada di luar batas")
        if not self.harga_dalam_batas(harga_jual):
            raise HargaProdukTidakValid("harga jual berada di luar batas")
        if not self.harga_jual_wajar(harga_beli, harga_jual):
            raise MarginKeuntunganTidakWajarError(
                "harga jual tidak memenuhi margin keuntungan minimum"
            )

        self._harga_beli = harga_beli
        self._harga_jual = harga_jual

    @contextmanager
    def transaksi(self) -> Iterator[Kios]:
        """Mengembalikan harga produk jika transaksi mengalami kegagalan."""
        harga_beli_semula = self._harga_beli
        harga_jual_semula = self._harga_jual

        try:
            yield self
        except Exception:
            self._harga_beli = harga_beli_semula
            self._harga_jual = harga_jual_semula
            raise

    def keterangan(self) -> str:
        """Menghasilkan keterangan produk dengan kolom yang rapi."""
        return (
            f"{self._kode:<8} "
            f"{self._nama:<25} "
            f"{self.format_rupiah(self._harga_jual):>15}"
        )
