"""Menangani perintah konsol menggunakan match."""


def jalankan_perintah(perintah: str) -> str:
    """Mengembalikan respons berdasarkan perintah."""
    perintah_bersih = perintah.lower().strip()

    match perintah_bersih.split():
        case [*_] if perintah_bersih == "daftar":
            return "Menampilkan daftar alat."
        case [*_] if perintah_bersih == "total":
            return "Menampilkan total biaya."
        case [*_] if perintah_bersih == "keluar":
            return "Program selesai."
        case [*_] if perintah_bersih == "bantuan":
            return "Perintah: daftar, total, keluar, bantuan."
        case _:
            return "Perintah tidak dikenal."
