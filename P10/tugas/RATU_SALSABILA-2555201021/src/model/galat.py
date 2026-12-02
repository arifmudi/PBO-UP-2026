"""Hierarki eksepsi untuk aplikasi SIPALA."""


class SipalaError(Exception):
    """Kesalahan dasar aplikasi SIPALA."""


class DataTidakValid(SipalaError, ValueError):
    """Data masukan tidak memiliki bentuk yang valid."""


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
    """Pelanggaran aturan usaha SIPALA."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama sudah ada dalam satu transaksi."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat melebihi batas per transaksi."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi selesai atau batal tidak boleh diubah."""