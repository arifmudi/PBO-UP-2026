"""Hierarki eksepsi untuk sistem SIPALA."""


class SipalaError(Exception):
    """Induk seluruh kegagalan dari aturan SIPALA."""


class DataTidakValidError(SipalaError, ValueError):
    """Masukan tidak memenuhi bentuk yang sah."""


class TarifTidakValidError(DataTidakValidError):
    """Tarif berada di luar rentang yang wajar."""


class NikTidakValidError(DataTidakValidError):
    """NIK bukan 16 digit angka."""


class HariTidakValidError(DataTidakValidError):
    """Jumlah hari tidak masuk akal."""


class TeleponTidakValidError(DataTidakValidError):
    """Nomor telepon tidak sah."""


class BarisPendataanRusakError(DataTidakValidError):
    """Baris CSV tidak dapat dibaca."""


class AturanUsahaDilanggarError(SipalaError):
    """Masukan benar tetapi dilarang aturan usaha."""


class AlatSudahAdaDalamSewaError(AturanUsahaDilanggarError):
    """Alat yang sama dimasukkan dua kali."""


class BatasAlatTerlampauiError(AturanUsahaDilanggarError):
    """Jumlah alat melebihi batas transaksi."""


class TransaksiTerkunciError(AturanUsahaDilanggarError):
    """Transaksi selesai atau batal tidak boleh diubah."""

