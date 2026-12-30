"""Mengelola perhitungan harga sewa berbagai alat tani."""

from src.model.alat_tani import AlatTani


class DaftarHarga:
    """Menghitung dan membandingkan biaya sewa berbagai alat."""

    def __init__(self, daftar: list[AlatTani]) -> None:
        """Menyimpan daftar alat tani untuk perhitungan."""
        if not daftar:
            raise ValueError("daftar alat tidak boleh kosong")
        self._daftar = list(daftar)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        """Mengembalikan nama dan biaya sewa setiap alat."""
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._daftar
        ]

    def termurah(self, jumlah_hari: int) -> AlatTani:
        """Mengembalikan alat dengan biaya sewa paling murah."""
        return min(
            self._daftar,
            key=lambda alat: alat.biaya_sewa(jumlah_hari),
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        """Menghitung total biaya sewa seluruh alat."""
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat in self._daftar
        )
