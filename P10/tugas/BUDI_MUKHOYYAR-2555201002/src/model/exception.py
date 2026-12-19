
class SipalaError(Exception):
    """Kelas dasar untuk seluruh kesalahan khusus aplikasi Sipala."""


class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Kesalahan ketika bentuk atau isi data masukan tidak valid."""


class TarifTidakValid(DataTidakValid):
    """Tarif berada di luar rentang yang diperbolehkan."""


class NikTidakValid(DataTidakValid):
    """NIK bukan 16 digit angka."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari sewa tidak masuk akal."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak sah."""


class BarisPendataanRusak(DataTidakValid):
    """Baris data CSV tidak dapat dibaca."""


class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Kesalahan ketika transaksi melanggar aturan usaha."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama dimasukkan dua kali dalam satu transaksi."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat melebihi batas sepuluh dalam satu transaksi."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi yang sudah selesai atau batal masih diubah."""
