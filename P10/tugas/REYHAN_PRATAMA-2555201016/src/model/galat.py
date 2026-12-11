"""Hierarki exception untuk aplikasi SIPALA."""


class SipalaError(Exception):
    """Exception dasar aplikasi SIPALA."""


class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Kesalahan pada data masukan yang tidak valid."""


class TarifTidakValid(DataTidakValid):
    """Tarif berada di luar rentang yang wajar."""


class NikTidakValid(DataTidakValid):
    """NIK tidak terdiri dari 16 digit."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari sewa tidak wajar."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak valid."""


class BarisPendataanRusak(DataTidakValid):
    """Baris data CSV tidak dapat dibaca."""


class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Pelanggaran aturan usaha."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama sudah ada dalam transaksi."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam transaksi melebihi batas."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi yang sudah selesai atau dibatalkan tidak boleh diubah."""
