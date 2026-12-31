"""Penerjemah galat Kios menjadi pesan yang mudah dipahami."""

from src.model.galat_kios import (
    AturanKiosError,
    BarisProdukRusak,
    DataKiosTidakValid,
    FormatHargaTidakValid,
    HargaProdukTidakValid,
    KiosError,
    KodeProdukTidakValid,
    MarginKeuntunganTidakWajarError,
    NamaProdukTidakValid,
)


def terjemahkan_galat(galat: Exception) -> str:
    """Mengubah galat teknis menjadi pesan untuk pemilik Kios."""
    pesan_khusus: tuple[tuple[type[Exception], str], ...] = (
        (KodeProdukTidakValid, "Kode produk harus diisi dengan benar."),
        (NamaProdukTidakValid, "Nama produk harus diisi dengan benar."),
        (FormatHargaTidakValid, "Format harga harus berupa angka, misalnya Rp10.000."),
        (HargaProdukTidakValid, "Harga produk harus berada dalam batas yang ditentukan."),
        (BarisProdukRusak, "Data produk tidak lengkap atau susunannya salah."),
        (MarginKeuntunganTidakWajarError, "Harga jual harus memenuhi margin keuntungan minimum."),
        (DataKiosTidakValid, "Data produk tidak valid. Periksa kembali masukan."),
        (AturanKiosError, "Operasi tidak sesuai dengan aturan usaha Kios."),
        (KiosError, "Terjadi kesalahan dalam pengelolaan Kios."),
    )

    for jenis_galat, pesan in pesan_khusus:
        if isinstance(galat, jenis_galat):
            return pesan

    return "Terjadi kesalahan yang tidak dikenali."
