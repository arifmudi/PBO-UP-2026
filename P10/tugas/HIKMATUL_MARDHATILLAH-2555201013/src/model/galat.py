"""Hierarki eksepsi khusus untuk sistem SIPALA."""

class SipalaError(Exception):
    """Induk seluruh kegagalan yang berasal dari aturan SIPALA sendiri."""

class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Masukan tidak memenuhi bentuk yang sah."""

class TarifTidakValid(DataTidakValid):
    """Tarif di luar rentang yang wajar bagi UPJA."""

class NikTidakValid(DataTidakValid):
    """NIK bukan 16 digit angka."""

class HariTidakValid(DataTidakValid):
    """Jumlah hari tidak masuk akal."""

class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak sah."""

class BarisPendataanRusak(DataTidakValid):
    """Baris pendataan tidak dapat dibaca."""

class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Masukan sah, tetapi tidak diizinkan menurut aturan usaha UPJA."""

class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama tidak boleh dimasukkan dua kali dalam satu transaksi."""

class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam satu transaksi melebihi batas."""

class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi yang sudah selesai atau batal tidak boleh diubah."""
