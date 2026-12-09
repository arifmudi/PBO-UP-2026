"""Program utama demonstrasi PBO pertemuan 7."""

from src.model.alat_tani import AlatTani
from src.model.traktor import Traktor
from src.model.pompa_air import PompaAir
from src.model.perontok import Perontok
from src.model.daftar_harga import DaftarHarga
from src.ui.perintah_konsol import PerintahKonsol
from src.format_nilai import sebagai_teks


def main() -> None:
    alat: list[AlatTani] = [
        Traktor("TR-01", "Traktor Roda Dua Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air 3 Inci", 75_000, 600),
        Perontok("PR-01", "Mesin Perontok Padi", 200_000, 900),
    ]

    print("=== DEMONSTRASI POLIMORFISME ===")
    for item in alat:
        print(item)
        print(
            f"    1 hari: {AlatTani.format_rupiah(item.biaya_sewa(1))}  "
            f"3 hari: {AlatTani.format_rupiah(item.biaya_sewa(3))}"
        )

    print("\n=== DAFTAR HARGA ===")
    daftar = DaftarHarga(alat)
    print(daftar.tabel(3))
    print(
        "Total semua alat:",
        AlatTani.format_rupiah(daftar.total_bila_semua_disewa(3)),
    )

    print("\n=== PERINTAH KONSOL ===")
    konsol = PerintahKonsol(daftar, alat)
    for perintah in [
        "bantuan",
        "harga TR-01 3",
        "termurah 3",
        "harga XX-99 1",
    ]:
        print(f"> {perintah}")
        print(konsol.jalankan(perintah))

    print("\n=== SINGLEDISPATCH ===")
    print("Bilangan bulat:", sebagai_teks(150_000))
    print("Bilangan pecahan:", sebagai_teks(0.25))
    print("Daftar nilai:", sebagai_teks([10_000, "Traktor", 0.5]))


if __name__ == "__main__":
    main()