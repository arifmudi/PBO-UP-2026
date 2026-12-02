
"""Penerjemah exception untuk memberikan pesan kepada pengguna."""

from src.model.galat import (
    AturanUsahaDilanggar,
    DataTidakValid,
    SipalaError,
    TarifTidakValid,
    TransaksiTerkunci,
)


def terjemahkan_galat(galat: SipalaError) -> str:
    """Mengubah exception menjadi pesan yang mudah dipahami."""
    try:
        raise galat
    except TarifTidakValid:
        return "Tarif tidak wajar. Silakan periksa kembali angkanya."
    except TransaksiTerkunci:
        return "Transaksi ini sudah ditutup dan tidak dapat diubah."
    except DataTidakValid:
        return "Ada masukan yang tidak sah. Silakan ketik ulang."
    except AturanUsahaDilanggar:
        return "Tindakan itu tidak diizinkan menurut aturan UPJA."
    except SipalaError:
        return "Terjadi kesalahan pada sistem. Hubungi pengurus."
