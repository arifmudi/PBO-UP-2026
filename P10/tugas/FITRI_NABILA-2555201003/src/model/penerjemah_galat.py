"""Penerjemah eksepsi menjadi pesan yang mudah dipahami pengguna."""

from src.model.galat import (
    AturanUsahaDilanggar,
    BarisPendataanRusak,
    DataTidakValid,
    SipalaError,
)


def terjemahkan_galat(galat: Exception) -> str:
    """Mengubah eksepsi menjadi pesan yang ramah bagi pemilik kios."""
    if isinstance(galat, BarisPendataanRusak):
        return (
            "Data produk tidak dapat dibaca. "
            "Periksa kembali format dan isi data."
        )

    if isinstance(galat, DataTidakValid):
        return (
            "Data produk tidak valid. "
            "Periksa kembali kode, nama, harga, dan stok."
        )

    if isinstance(galat, AturanUsahaDilanggar):
        return (
            "Transaksi tidak dapat dilanjutkan karena "
            "melanggar aturan usaha."
        )

    if isinstance(galat, SipalaError):
        return "Terjadi kesalahan pada sistem kios."

    return "Terjadi kesalahan yang tidak terduga. Silakan coba kembali."
