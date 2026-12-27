"""Mengelola perhitungan biaya sewa berbagai jenis alat."""

from src.model.alat_tani import AlatTani


class DaftarHarga:
    """Menyusun daftar harga tanpa membedakan jenis alat."""

    def __init__(self, alat: list[AlatTani]) -> None:
        if not alat:
            raise ValueError(
                "daftar harga tidak dapat disusun dari daftar kosong"
            )
        self._alat = list(alat)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        """Menghitung biaya sewa setiap alat."""
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._alat
        ]

    def termurah(self, jumlah_hari: int) -> AlatTani:
        """Mengembalikan alat dengan biaya sewa termurah."""
        return min(
            self._alat,
            key=lambda alat: alat.biaya_sewa(jumlah_hari),
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        """Menghitung total biaya seluruh alat."""
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat in self._alat
        )

    def tabel(self, jumlah_hari: int) -> str:
        """Menyusun tabel biaya sewa."""
        baris = [
            f"{nama}: {AlatTani.format_rupiah(biaya)}"
            for nama, biaya in self.biaya_semua(jumlah_hari)
        ]
        return "\n".join(baris)