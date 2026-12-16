"""Model domain: kios penjualan hasil pertanian."""

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Final

from .galat import (
    AturanUsahaDilanggar,
    BarisPendataanRusak,
    DataTidakValid,
    SipalaError,
    TarifTidakValid,
)

class Kios:
    """Mewakili produk hasil pertanian yang dijual di kios."""

    PERSEN_MARGIN_MINIMUM: Final[int] = 15
    HARGA_MINIMUM: Final[int] = 1_000
    STOK_MINIMUM: Final[int] = 0
    PEMISAH_BARIS: Final[str] = ";"

    _jumlah_terdaftar: int = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        harga_beli: int,
        harga_jual: int,
        stok: int,
    ) -> None:
        """Membuat produk baru setelah memvalidasi seluruh data."""
        if not isinstance(kode, str) or not kode.strip():
            raise DataTidakValid("Kode produk tidak boleh kosong.")
        if not isinstance(nama, str) or not nama.strip():
            raise DataTidakValid("Nama produk tidak boleh kosong.")

        for nilai, nama_nilai in (
            (harga_beli, "Harga beli"),
            (harga_jual, "Harga jual"),
            (stok, "Stok"),
        ):
            if isinstance(nilai, bool) or not isinstance(nilai, int):
                raise DataTidakValid(
                    f"{nama_nilai} harus berupa bilangan bulat."
                )

        if harga_beli < self.HARGA_MINIMUM:
            raise TarifTidakValid("Harga beli tidak valid.")
        if not self.harga_jual_wajar(harga_beli, harga_jual):
            raise TarifTidakValid(
                "Harga jual tidak memenuhi margin minimum."
            )
        if stok < self.STOK_MINIMUM:
            raise DataTidakValid("Stok tidak boleh negatif.")

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._harga_beli = harga_beli
        self._harga_jual = harga_jual
        self._stok = stok

        Kios._jumlah_terdaftar += 1

    @property
    def kode(self) -> str:
        """Mengembalikan kode produk."""
        return self._kode

    @property
    def nama(self) -> str:
        """Mengembalikan nama produk."""
        return self._nama

    @property
    def harga_beli(self) -> int:
        """Mengembalikan harga beli produk."""
        return self._harga_beli

    @property
    def harga_jual(self) -> int:
        """Mengembalikan harga jual produk."""
        return self._harga_jual

    @property
    def stok(self) -> int:
        """Mengembalikan jumlah stok produk."""
        return self._stok

    @staticmethod
    def harga_jual_wajar(harga_beli: int, harga_jual: int) -> bool:
        """Memeriksa apakah harga jual memenuhi margin minimum."""
        if (
            isinstance(harga_beli, bool)
            or isinstance(harga_jual, bool)
            or not isinstance(harga_beli, int)
            or not isinstance(harga_jual, int)
            or harga_beli < Kios.HARGA_MINIMUM
        ):
            return False

        minimum = (
            harga_beli * (100 + Kios.PERSEN_MARGIN_MINIMUM) + 99
        ) // 100

        return harga_jual >= minimum

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        """Mengubah angka menjadi format rupiah."""
        if isinstance(nilai, bool) or not isinstance(nilai, int):
            raise DataTidakValid(
                "Nilai rupiah harus berupa bilangan bulat."
            )
        return "Rp" + f"{nilai:,}".replace(",", ".")

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Membaca teks harga dalam format rupiah."""
        if not isinstance(teks, str):
            raise TarifTidakValid("Harga harus ditulis sebagai teks.")

        bersih = (
            teks.strip()
            .replace("Rp", "")
            .replace(".", "")
            .replace(" ", "")
        )
        try:
            return int(bersih)
        except ValueError as penyebab:
            raise TarifTidakValid(
                f"Tarif tidak dapat dibaca dari '{teks}'."
            ) from penyebab

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah produk yang telah didaftarkan."""
        return cls._jumlah_terdaftar

    @classmethod
    def dari_baris_csv(cls, baris: str) -> "Kios":
        """Membuat produk dari teks kode;nama;harga_beli;harga_jual;stok."""
        if not isinstance(baris, str):
            raise BarisPendataanRusak(
                "Baris pendataan harus berupa teks."
            )

        bagian = baris.split(cls.PEMISAH_BARIS)
        if len(bagian) != 5:
            raise BarisPendataanRusak(
                "Baris harus berisi lima bagian."
            )

        kode, nama, beli, jual, stok = (
            item.strip() for item in bagian
        )

        try:
            jumlah_stok = int(stok)
        except ValueError as penyebab:
            raise BarisPendataanRusak(
                "Stok harus berupa bilangan bulat."
            ) from penyebab

        return cls(
            kode,
            nama,
            cls.baca_rupiah(beli),
            cls.baca_rupiah(jual),
            jumlah_stok,
        )

    def ubah_stok(self, perubahan: int) -> None:
        """Mengubah stok jika jumlahnya tetap memenuhi aturan."""
        if isinstance(perubahan, bool) or not isinstance(perubahan, int):
            raise DataTidakValid(
                "Perubahan stok harus berupa bilangan bulat."
            )

        stok_baru = self._stok + perubahan
        if stok_baru < self.STOK_MINIMUM:
            raise AturanUsahaDilanggar("Stok tidak mencukupi.")

        self._stok = stok_baru

    @contextmanager
    def transaksi_stok(self) -> Iterator["Kios"]:
        """Mengembalikan stok semula jika transaksi gagal."""
        stok_semula = self._stok
        try:
            yield self
        except Exception:
            self._stok = stok_semula
            raise

    def keterangan(self) -> str:
        """Mengembalikan informasi produk."""
        return (
            f"[{self._kode}] {self._nama} — "
            f"{self.format_rupiah(self._harga_jual)}"
        )

    def baris_daftar(self) -> str:
        """Menghasilkan informasi produk dengan kolom rata."""
        return (
            f"{self._kode:<10} "
            f"{self._nama:<20} "
            f"{self.format_rupiah(self._harga_jual):>15} "
            f"{self._stok:>8}"
        )

def terjemahkan_galat(galat: SipalaError) -> str:
    """Mengubah galat menjadi pesan yang mudah dipahami pemilik kios."""
    if isinstance(galat, TarifTidakValid):
        return "Tarif tidak valid. Periksa kembali harga produk."
    if isinstance(galat, BarisPendataanRusak):
        return "Data produk tidak terbaca. Periksa format pendataan."
    if isinstance(galat, DataTidakValid):
        return "Data yang dimasukkan tidak valid. Silakan periksa kembali."
    if isinstance(galat, AturanUsahaDilanggar):
        return f"Transaksi tidak diizinkan: {galat}"
    return "Terjadi kesalahan pada kios. Hubungi pengelola."