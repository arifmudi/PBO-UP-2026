
"""Penerjemah galat menjadi pesan yang mudah dipahami pemilik Kios."""

from src.model.kios_exception import (
    BarisPendataanRusak,
    HargaProdukTidakValid,
    KiosError,
    KodeProdukTidakValid,
    MarginTidakMemenuhi,
    NamaProdukTidakValid,
    StokProdukTidakValid,
    StokTidakCukup,
)


def terjemahkan_galat_kios(galat: KiosError) -> str:
    """Mengubah galat Kios menjadi pesan yang mudah dipahami."""
    daftar_pesan: tuple[tuple[type[KiosError], str], ...] = (
        (
            KodeProdukTidakValid,
            "Kode produk tidak boleh kosong atau tidak valid.",
        ),
        (
            NamaProdukTidakValid,
            "Nama produk tidak boleh kosong atau tidak valid.",
        ),
        (
            BarisPendataanRusak,
            "Format data produk rusak. Periksa kembali lima kolom data.",
        ),
        (
            HargaProdukTidakValid,
            "Harga produk harus berupa bilangan bulat yang valid.",
        ),
        (
            StokProdukTidakValid,
            "Stok produk tidak boleh bernilai negatif.",
        ),
        (
            MarginTidakMemenuhi,
            "Harga jual belum memenuhi margin keuntungan minimum.",
        ),
        (
            StokTidakCukup,
            "Stok produk tidak mencukupi permintaan.",
        ),
    )

    for jenis_galat, pesan in daftar_pesan:
        if isinstance(galat, jenis_galat):
            return pesan

    return "Terjadi kesalahan dalam pengelolaan Kios."
