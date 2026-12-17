from __future__ import annotations

"""Model Kios: validasi barang, transaksi penjualan, dan pesan galat."""

from collections.abc import Iterator
from contextlib import contextmanager

from src.model.galat import (
    AturanUsahaDilanggar,
    BarangTidakDitemukan,
    DataTidakValid,
    HargaBarangTidakValid,
    JumlahBarangTidakValid,
    KodeBarangTidakValid,
    NamaBarangTidakValid,
    SipalaError,
    StokTidakCukup,
)


class Kios:
    """Mengelola persediaan dan penjualan barang pada sebuah kios."""

    def __init__(self) -> None:
        self._barang: dict[str, tuple[str, int, int]] = {}
        self._penjualan: list[tuple[str, int, int]] = []

    @staticmethod
    def baca_harga(teks: str) -> int:
        """Membaca harga seperti 'Rp15.000' dan menyimpan penyebab jika gagal."""
        bersih = (
            teks.strip()
            .replace("Rp", "")
            .replace("rp", "")
            .replace(".", "")
            .replace(" ", "")
        )
        try:
            harga = int(bersih)
        except ValueError as penyebab:
            raise HargaBarangTidakValid(
                f"Harga '{teks}' bukan nominal rupiah yang sah."
            ) from penyebab
        if harga <= 0:
            raise HargaBarangTidakValid("Harga barang harus lebih dari nol.")
        return harga

    def daftarkan_barang(
        self, kode: str, nama: str, harga: int, stok: int
    ) -> None:
        """Mendaftarkan barang baru ke persediaan kios."""
        if not kode.strip():
            raise KodeBarangTidakValid("Kode barang tidak boleh kosong.")
        if not nama.strip():
            raise NamaBarangTidakValid("Nama barang tidak boleh kosong.")
        if harga <= 0:
            raise HargaBarangTidakValid("Harga barang harus lebih dari nol.")
        if stok <= 0:
            raise JumlahBarangTidakValid("Stok awal harus lebih dari nol.")
        if kode in self._barang:
            raise AturanUsahaDilanggar(f"Barang dengan kode {kode} sudah terdaftar.")
        self._barang[kode] = (nama, harga, stok)

    def tambah_stok(self, kode: str, jumlah: int) -> None:
        """Menambah persediaan barang yang sudah terdaftar."""
        if jumlah <= 0:
            raise JumlahBarangTidakValid("Jumlah penambahan stok harus lebih dari nol.")
        if kode not in self._barang:
            raise BarangTidakDitemukan(f"Barang dengan kode {kode} belum terdaftar.")
        nama, harga, stok = self._barang[kode]
        self._barang[kode] = (nama, harga, stok + jumlah)

    def jual(self, kode: str, jumlah: int) -> int:
        """Mencatat penjualan dan mengembalikan total harga."""
        if jumlah <= 0:
            raise JumlahBarangTidakValid("Jumlah pembelian harus lebih dari nol.")
        if kode not in self._barang:
            raise BarangTidakDitemukan(f"Barang dengan kode {kode} belum terdaftar.")
        nama, harga, stok = self._barang[kode]
        if jumlah > stok:
            raise StokTidakCukup(
                f"Stok {nama} hanya {stok}, tidak cukup untuk pembelian {jumlah}."
            )
        self._barang[kode] = (nama, harga, stok - jumlah)
        total = harga * jumlah
        self._penjualan.append((kode, jumlah, total))
        return total

    def stok(self, kode: str) -> int:
        """Mengembalikan jumlah stok barang."""
        if kode not in self._barang:
            raise BarangTidakDitemukan(f"Barang dengan kode {kode} belum terdaftar.")
        return self._barang[kode][2]

    @property
    def penjualan(self) -> tuple[tuple[str, int, int], ...]:
        """Riwayat penjualan yang tidak dapat diubah langsung."""
        return tuple(self._penjualan)

    @contextmanager
    def transaksi(self) -> Iterator[Kios]:
        """Membatalkan seluruh perubahan persediaan jika transaksi gagal."""
        stok_semula = self._barang.copy()
        penjualan_semula = self._penjualan.copy()
        try:
            yield self
        except Exception:
            self._barang = stok_semula
            self._penjualan = penjualan_semula
            raise


def terjemahkan_galat(galat: SipalaError) -> str:
    """Mengubah jenis galat menjadi pesan yang mudah dipahami pemilik kios."""
    try:
        raise galat
    except KodeBarangTidakValid:
        return "Kode barang belum benar. Periksa kembali kode yang dimasukkan."
    except NamaBarangTidakValid:
        return "Nama barang harus diisi terlebih dahulu."
    except HargaBarangTidakValid:
        return "Harga barang tidak valid. Masukkan nominal rupiah yang benar."
    except JumlahBarangTidakValid:
        return "Jumlah barang harus berupa angka lebih dari nol."
    except BarangTidakDitemukan:
        return "Barang belum terdaftar. Periksa kode barang atau daftarkan dahulu."
    except StokTidakCukup:
        return "Stok tidak mencukupi. Kurangi jumlah pembelian atau tambah stok."
    except DataTidakValid:
        return "Data yang dimasukkan belum benar. Silakan periksa kembali."
    except AturanUsahaDilanggar:
        return "Transaksi tidak dapat dilakukan karena aturan kios."
    except SipalaError:
        return "Terjadi kendala pada kios. Silakan hubungi pengelola."
