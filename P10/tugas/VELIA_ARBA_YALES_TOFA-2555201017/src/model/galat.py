"""Hierarki exception khusus untuk sistem Sipala."""


class SipalaError(Exception):
    """Exception dasar sistem Sipala."""


# Cabang 1: Kesalahan data
class DataTidakValid(SipalaError, ValueError):
    """Kesalahan akibat data yang tidak valid."""


class TarifTidakValid(DataTidakValid):
    """Tarif tidak valid."""


class NikTidakValid(DataTidakValid):
    """NIK tidak valid."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari tidak valid."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak valid."""


class BarisPendataanRusak(DataTidakValid):
    """Baris pendataan mengalami kerusakan."""


# Cabang 2: Pelanggaran aturan usaha
class AturanUsahaDilanggar(SipalaError):
    """Pelanggaran aturan usaha."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat sudah tercatat dalam penyewaan."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Batas jumlah alat terlampaui."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi sudah terkunci."""

# Galat khusus untuk pengelolaan Kios pada Tugas 4.
class KodeBarangTidakValid(DataTidakValid):
    """Kode barang kosong atau tidak sesuai."""


class NamaBarangTidakValid(DataTidakValid):
    """Nama barang kosong atau tidak sesuai."""


class HargaBarangTidakValid(DataTidakValid):
    """Harga barang bukan nominal positif yang sah."""


class JumlahBarangTidakValid(DataTidakValid):
    """Jumlah barang yang dimasukkan bukan bilangan positif."""


class BarangTidakDitemukan(AturanUsahaDilanggar):
    """Barang yang diminta belum terdaftar di kios."""


class StokTidakCukup(AturanUsahaDilanggar):
    """Stok barang tidak mencukupi jumlah pembelian."""
