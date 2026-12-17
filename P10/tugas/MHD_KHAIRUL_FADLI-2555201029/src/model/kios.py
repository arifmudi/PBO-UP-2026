"""Model domain Kios dengan hierarki galat dan transaksi."""

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Final


class SipalaError(Exception):
    """Induk seluruh galat domain."""


class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Induk galat data yang tidak valid."""


class KodeProdukTidakValid(DataTidakValid):
    """Kode produk tidak valid."""


class NamaProdukTidakValid(DataTidakValid):
    """Nama produk tidak valid."""


class HargaModalTidakValid(DataTidakValid):
    """Harga modal tidak valid."""


class StokTidakValid(DataTidakValid):
    """Stok tidak valid."""


class BarisPendataanRusak(DataTidakValid):
    """Format baris pendataan tidak valid."""


class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Induk pelanggaran aturan usaha."""


class MarginTidakTerpenuhi(AturanUsahaDilanggar):
    """Margin keuntungan tidak memenuhi ketentuan."""


class ProdukSudahTerdaftar(AturanUsahaDilanggar):
    """Produk sudah terdaftar."""


class ProdukTidakDitemukan(AturanUsahaDilanggar):
    """Produk tidak ditemukan."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi tidak dapat dimulai."""


class Kios:
    """Satu produk yang dijual oleh UMKM Kios."""

    MARGIN_MINIMUM_PERSEN: Final[int] = 10
    HARGA_MINIMUM: Final[int] = 1
    STOK_MINIMUM: Final[int] = 0
    PEMISAH_BARIS: Final[str] = ";"
    JUMLAH_KOLOM_BARIS: Final[int] = 5
    _jumlah_produk_terdaftar: int = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        harga_modal: int,
        harga_jual: int,
        stok: int,
    ) -> None:
        """Membuat produk baru dengan data tervalidasi."""
        kode_bersih = kode.strip()
        nama_bersih = nama.strip()

        if not kode_bersih:
            raise KodeProdukTidakValid("Kode produk tidak boleh kosong.")
        if not nama_bersih:
            raise NamaProdukTidakValid("Nama produk tidak boleh kosong.")
        if harga_modal < self.HARGA_MINIMUM:
            raise HargaModalTidakValid("Harga modal harus lebih dari nol.")
        if harga_jual < self.HARGA_MINIMUM:
            raise MarginTidakTerpenuhi("Harga jual harus lebih dari nol.")
        if not self.harga_wajar(harga_modal, harga_jual):
            raise MarginTidakTerpenuhi(
                "Harga jual harus memenuhi margin minimum 10%."
            )
        if stok < self.STOK_MINIMUM:
            raise StokTidakValid("Stok tidak boleh minus.")

        self._kode = kode_bersih
        self._nama = nama_bersih
        self._harga_modal = harga_modal
        self._harga_jual = harga_jual
        self._stok = stok
        Kios._jumlah_produk_terdaftar += 1

    @property
    def kode(self) -> str:
        """Mengembalikan kode produk."""
        return self._kode

    @property
    def nama(self) -> str:
        """Mengembalikan nama produk."""
        return self._nama

    @property
    def harga_modal(self) -> int:
        """Mengembalikan harga modal."""
        return self._harga_modal

    @property
    def harga_jual(self) -> int:
        """Mengembalikan harga jual."""
        return self._harga_jual

    @property
    def stok(self) -> int:
        """Mengembalikan jumlah stok."""
        return self._stok

    @classmethod
    def jumlah_produk_terdaftar(cls) -> int:
        """Mengembalikan jumlah produk yang berhasil dibuat."""
        return cls._jumlah_produk_terdaftar

    @classmethod
    def dari_baris(cls, baris: str) -> Kios:
        """Membuat produk dari baris pendataan."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_BARIS:
            raise BarisPendataanRusak(
                f"Baris harus berisi {cls.JUMLAH_KOLOM_BARIS} bagian."
            )

        kode, nama, modal, jual, stok = bagian

        harga_modal = baca_rupiah(modal)
        harga_jual = baca_rupiah(jual)

        if not stok.strip().isdigit():
            raise StokTidakValid("Stok harus berupa angka.")

        return cls(
            kode.strip(),
            nama.strip(),
            harga_modal,
            harga_jual,
            int(stok),
        )

    @staticmethod
    def harga_wajar(harga_modal: int, harga_jual: int) -> bool:
        """Memeriksa margin minimum harga jual."""
        if harga_modal < Kios.HARGA_MINIMUM:
            return False
        if harga_jual < Kios.HARGA_MINIMUM:
            return False
        return (
            harga_jual * 100
            >= harga_modal * (100 + Kios.MARGIN_MINIMUM_PERSEN)
        )

    def format_laporan(self) -> str:
        """Menyusun laporan produk."""
        harga = f"Rp{self._harga_jual:>12,}".replace(",", ".")
        return (
            f"{self._kode:<8} "
            f"{self._nama:<20} "
            f"{harga} "
            f"{self._stok:>5} unit"
        )


def baca_rupiah(teks: str) -> int:
    """Membaca harga dalam format rupiah dan menyimpan penyebab galat."""
    bersih = teks.strip().replace("Rp", "").replace("rp", "")
    bersih = bersih.replace(".", "").replace(" ", "")

    try:
        nilai = int(bersih)
    except ValueError as galat:
        raise HargaModalTidakValid(
            f"Format rupiah tidak valid: {teks}."
        ) from galat

    if nilai < Kios.HARGA_MINIMUM:
        raise HargaModalTidakValid("Harga harus lebih dari nol.")

    return nilai


class InventarisKios:
    """Mengelola kumpulan produk dan transaksi inventaris."""

    def __init__(self) -> None:
        self._produk: dict[str, Kios] = {}
        self._dalam_transaksi = False

    def tambah(self, produk: Kios) -> None:
        """Menambahkan produk ke inventaris."""
        if produk.kode in self._produk:
            raise ProdukSudahTerdaftar(
                f"Produk {produk.kode} sudah terdaftar."
            )
        self._produk[produk.kode] = produk

    def ambil(self, kode: str) -> Kios:
        """Mengambil produk berdasarkan kode."""
        if kode not in self._produk:
            raise ProdukTidakDitemukan(
                f"Produk {kode} tidak ditemukan."
            )
        return self._produk[kode]

    def hapus(self, kode: str) -> None:
        """Menghapus produk berdasarkan kode."""
        if kode not in self._produk:
            raise ProdukTidakDitemukan(
                f"Produk {kode} tidak ditemukan."
            )
        del self._produk[kode]

    def daftar_kode(self) -> tuple[str, ...]:
        """Mengembalikan seluruh kode produk."""
        return tuple(self._produk)

    @contextmanager
    def transaksi(self) -> Iterator[None]:
        """Menjalankan transaksi yang dapat dibatalkan seluruhnya."""
        if self._dalam_transaksi:
            raise TransaksiTerkunci("Transaksi lain sedang berlangsung.")

        cadangan = self._produk.copy()
        self._dalam_transaksi = True

        try:
            yield
        except Exception:
            self._produk = cadangan
            raise
        finally:
            self._dalam_transaksi = False



def pesan_untuk_pemilik(galat: Exception) -> str:
    """Mengubah galat menjadi pesan yang mudah dipahami."""
    penerjemah: tuple[tuple[type[Exception], str], ...] = (
        (KodeProdukTidakValid, "Periksa kembali kode produk."),
        (NamaProdukTidakValid, "Nama produk harus diisi."),
        (HargaModalTidakValid, "Periksa format dan nilai harga modal."),
        (StokTidakValid, "Jumlah stok harus tidak negatif."),
        (BarisPendataanRusak, "Periksa susunan data produk."),
        (MarginTidakTerpenuhi, "Harga jual belum memenuhi aturan keuntungan."),
        (ProdukSudahTerdaftar, "Produk tersebut sudah ada."),
        (ProdukTidakDitemukan, "Produk yang dicari tidak tersedia."),
        (TransaksiTerkunci, "Selesaikan transaksi yang sedang berjalan."),
        (DataTidakValid, "Data produk tidak valid."),
        (AturanUsahaDilanggar, "Operasi tidak sesuai aturan usaha kios."),
        (SipalaError, "Terjadi kesalahan pada kegiatan kios."),
    )

    for jenis_galat, pesan in penerjemah:
        if isinstance(galat, jenis_galat):
            return pesan

    return "Terjadi kesalahan yang tidak dikenali."
