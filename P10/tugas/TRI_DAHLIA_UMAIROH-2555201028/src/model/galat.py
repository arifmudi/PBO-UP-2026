"""Hierarki eksepsi untuk sistem SIPALA."""


class SipalaError(Exception):
    """Induk seluruh kegagalan dari aturan SIPALA."""


class DataTidakValid(SipalaError, ValueError):
    """Masukan tidak memenuhi bentuk yang sah."""


class TarifTidakValid(DataTidakValid):
    """Tarif berada di luar rentang yang wajar."""


class NikTidakValid(DataTidakValid):
    """NIK bukan 16 digit angka."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari tidak masuk akal."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak sah."""


class BarisPendataanRusak(DataTidakValid):
    """Baris CSV tidak dapat dibaca."""


class AturanUsahaDilanggar(SipalaError):
    """Masukan benar tetapi dilarang aturan usaha."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama dimasukkan dua kali."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat melebihi batas transaksi."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi selesai atau batal tidak boleh diubah."""
