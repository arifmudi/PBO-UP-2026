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

# Hierarki galat Kios berdiri sendiri dan tidak menjadi turunan SipalaError.
class KiosError(Exception):
    """Exception dasar khusus untuk pengelolaan Kios."""


class KiosDataError(KiosError, ValueError):
    """Kesalahan data pada pengelolaan Kios."""


class KiosBusinessError(KiosError):
    """Pelanggaran aturan usaha pada pengelolaan Kios."""


class KodeBarangTidakValid(KiosDataError):
    """Kode barang kosong atau tidak sesuai."""


class NamaBarangTidakValid(KiosDataError):
    """Nama barang kosong atau tidak sesuai."""


class HargaBarangTidakValid(KiosDataError):
    """Harga barang bukan nominal positif yang sah."""


class JumlahBarangTidakValid(KiosDataError):
    """Jumlah barang yang dimasukkan bukan bilangan positif."""


class BarangTidakDitemukan(KiosBusinessError):
    """Barang yang diminta belum terdaftar di kios."""


class StokTidakCukup(KiosBusinessError):
    """Stok barang tidak mencukupi jumlah pembelian."""
