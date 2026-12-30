"""Hierarki exception domain SIPALA untuk praktikum P10."""


class SipalaError(Exception):
    """Exception dasar seluruh kesalahan domain SIPALA."""


class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Kesalahan pada data masukan atau validasi."""


class TarifTidakValid(DataTidakValid):
    """Tarif alat tidak valid."""


class NikTidakValid(DataTidakValid):
    """NIK penyewa tidak valid."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari penyewaan tidak valid."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak valid."""


class BarisPendataanRusak(DataTidakValid):
    """Baris data atau CSV tidak sesuai format."""


class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Pelanggaran aturan operasional usaha."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama sudah tercatat dalam transaksi."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam transaksi melampaui batas."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi tidak dapat diubah pada status saat ini."""
