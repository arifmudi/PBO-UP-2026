"""Model produk kios UMKM dengan penanganan galat."""

from collections.abc import Callable, Iterator
from contextlib import contextmanager
from typing import Final

from src.model.galat import (
    AturanUsahaDilanggar,
    DataTidakValid,
)


class ProdukSudahAda(AturanUsahaDilanggar):
    """Kode produk sudah terdaftar di kios."""


class Kios:
    """Mewakili produk yang dijual oleh kios UMKM."""

    MARGIN_KEUNTUNGAN_PERSEN: Final[int] = 10
    HARGA_MINIMUM: Final[int] = 1_000
    HARGA_MAKSIMUM: Final[int] = 100_000_000
    PEMISAH_BARIS: Final[str] = ";"
    JUMLAH_KOLOM_BARIS: Final[int] = 3

    _jumlah_produk: int = 0

    def __init__(self, kode: str, nama: str, harga: int) -> None:
        if not isinstance(kode, str) or not kode.strip():
            raise DataTidakValid("Kode produk tidak boleh kosong")

        if not isinstance(nama, str) or not nama.strip():
            raise DataTidakValid("Nama produk tidak boleh kosong")

        if not self.harga_wajar(harga):
            raise DataTidakValid("Harga produk tidak wajar")

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._harga = harga
        Kios._jumlah_produk += 1

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def harga(self) -> int:
        return self._harga

    def harga_jual(self) -> int:
        """Menghitung harga jual berdasarkan margin keuntungan."""
        return self._harga + (
            self._harga * self.MARGIN_KEUNTUNGAN_PERSEN // 100
        )

    @staticmethod
    def harga_wajar(nilai: int) -> bool:
        """Memeriksa apakah harga produk masih dalam batas wajar."""
        return (
            isinstance(nilai, int)
            and not isinstance(nilai, bool)
            and Kios.HARGA_MINIMUM <= nilai <= Kios.HARGA_MAKSIMUM
        )

    @classmethod
    def jumlah_produk(cls) -> int:
        """Mengembalikan jumlah produk yang berhasil dibuat."""
        return cls._jumlah_produk

    @classmethod
    def dari_baris(cls, baris: str) -> Kios:
        """Membuat produk dari baris kode, nama, dan harga."""
        if not isinstance(baris, str):
            raise DataTidakValid("Baris produk harus berupa teks")

        bagian = baris.split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_BARIS:
            raise DataTidakValid(
                "Baris harus berisi kode, nama, dan harga"
            )

        kode, nama, harga = bagian

        try:
            nilai_harga = int(harga.strip())
        except ValueError as exc:
            raise DataTidakValid("Harga harus berupa angka") from exc

        return cls(kode, nama, nilai_harga)

    def informasi(self) -> str:
        """Menampilkan informasi produk dengan format rapi."""
        return (
            f"{self._kode:<10} | "
            f"{self._nama:<20} | "
            f"Rp{self.harga_jual():>12,}".replace(",", ".")
        )


class DaftarKios:
    """Mengelola daftar produk dan transaksi pendaftaran secara aman."""

    def __init__(self) -> None:
        self._produk: dict[str, Kios] = {}

    @property
    def jumlah_produk(self) -> int:
        return len(self._produk)

    def cari(self, kode: str) -> Kios:
        """Mencari produk berdasarkan kode."""
        try:
            return self._produk[kode]
        except KeyError as exc:
            raise DataTidakValid(
                f"Produk dengan kode {kode!r} tidak ditemukan"
            ) from exc

    def tambah(self, produk: Kios) -> None:
        """Menambahkan produk jika kodenya belum digunakan."""
        if not isinstance(produk, Kios):
            raise DataTidakValid(
                "Data yang ditambahkan harus berupa produk Kios"
            )

        if produk.kode in self._produk:
            raise ProdukSudahAda(
                f"Produk dengan kode {produk.kode!r} sudah terdaftar"
            )

        self._produk[produk.kode] = produk

    @contextmanager
    def transaksi(self) -> Iterator[DaftarKios]:
        """Mengembalikan daftar ke kondisi semula jika terjadi kegagalan."""
        produk_semula = self._produk.copy()
        jumlah_semula = Kios._jumlah_produk

        try:
            yield self
        except Exception:
            self._produk = produk_semula
            Kios._jumlah_produk = jumlah_semula
            raise


def terjemahkan_galat(aksi: Callable[[], object]) -> str:
    """Menjalankan aksi dan menerjemahkan galat untuk pemilik kios."""
    try:
        aksi()
    except ProdukSudahAda as exc:
        return f"Produk gagal ditambahkan: {exc}"
    except DataTidakValid as exc:
        return f"Data produk tidak valid: {exc}"
    except AturanUsahaDilanggar as exc:
        return f"Aturan usaha dilanggar: {exc}"
    except Exception as exc:
        return f"Terjadi kesalahan yang tidak terduga: {exc}"

    return "Operasi berhasil."
