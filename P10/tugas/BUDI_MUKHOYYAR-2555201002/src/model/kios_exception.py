
"""Hierarki galat khusus untuk pengelolaan Kios."""


class KiosError(Exception):
    """Induk seluruh galat dalam pengelolaan Kios."""


class DataKiosTidakValid(KiosError, ValueError):  # noqa: N818
    """Galat akibat bentuk atau isi data produk tidak valid."""


class AturanKiosDilanggar(KiosError):  # noqa: N818
    """Galat akibat pelanggaran aturan usaha Kios."""


class KodeProdukTidakValid(DataKiosTidakValid):
    """Kode produk kosong atau tidak sesuai."""


class NamaProdukTidakValid(DataKiosTidakValid):
    """Nama produk kosong atau tidak sesuai."""


class HargaProdukTidakValid(DataKiosTidakValid):
    """Harga produk bukan nilai yang valid."""


class StokProdukTidakValid(DataKiosTidakValid):
    """Stok produk tidak valid."""


class BarisPendataanRusak(DataKiosTidakValid):
    """Format baris pendataan produk tidak sesuai."""


class MarginTidakMemenuhi(AturanKiosDilanggar):
    """Harga jual tidak memenuhi aturan margin Kios."""


class StokTidakCukup(AturanKiosDilanggar):
    """Stok produk tidak mencukupi permintaan."""
