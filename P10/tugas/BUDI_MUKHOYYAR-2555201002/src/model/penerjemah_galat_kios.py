
"""Penerjemah galat menjadi pesan yang mudah dipahami pemilik Kios."""

from src.model.kios_exception import (
    BarisPendataanRusak,
    HargaProdukTidakValid,
    KodeProdukTidakValid,
    KiosError,
    MarginTidakMemenuhi,
    NamaProdukTidakValid,
    StokProdukTidakValid,
    StokTidakCukup,
)


def terjemahkan_galat_kios(galat: KiosError) -> str:
    """Mengubah galat Kios menjadi pesan yang mudah dipahami."""
    if isinstance(galat, KodeProdukTidakValid):
        return "Kode produk tidak boleh kosong atau tidak valid."

    if isinstance(galat, NamaProdukTidakValid):
        return "Nama produk tidak boleh kosong atau tidak valid."

    if isinstance(galat, BarisPendataanRusak):
        return "Format data produk rusak. Periksa kembali lima kolom data."

    if isinstance(galat, HargaProdukTidakValid):
        return "Harga produk harus berupa bilangan bulat yang valid."

    if isinstance(galat, StokProdukTidakValid):
        return "Stok produk tidak boleh bernilai negatif."

    if isinstance(galat, MarginTidakMemenuhi):
        return "Harga jual belum memenuhi margin keuntungan minimum."

    if isinstance(galat, StokTidakCukup):
        return "Stok produk tidak mencukupi permintaan."

    if isinstance(galat, KiosError):
        return "Terjadi kesalahan dalam pengelolaan Kios."

    return "Terjadi kesalahan yang tidak diketahui."
