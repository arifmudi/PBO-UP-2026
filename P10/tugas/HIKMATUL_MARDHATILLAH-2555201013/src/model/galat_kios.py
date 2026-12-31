"""Hierarki galat khusus untuk pengelolaan Kios."""


class KiosError(Exception):
    """Induk seluruh galat khusus dalam sistem Kios."""


class DataKiosTidakValid(KiosError, ValueError):  # noqa: N818
    """Data produk tidak memenuhi format atau ketentuan masukan."""


class AturanKiosError(KiosError):
    """Data sah, tetapi melanggar aturan usaha Kios."""


class KodeProdukTidakValid(DataKiosTidakValid):
    """Kode produk kosong atau tidak sah."""


class NamaProdukTidakValid(DataKiosTidakValid):
    """Nama produk kosong atau tidak sah."""


class HargaProdukTidakValid(DataKiosTidakValid):
    """Harga produk berada di luar batas yang ditentukan."""


class BarisProdukRusak(DataKiosTidakValid):
    """Baris data produk tidak memiliki susunan yang benar."""


class FormatHargaTidakValid(DataKiosTidakValid):
    """Tulisan harga tidak dapat dikonversi menjadi angka."""


class MarginKeuntunganTidakWajarError(AturanKiosError):
    """Harga jual tidak memenuhi margin keuntungan minimum."""
