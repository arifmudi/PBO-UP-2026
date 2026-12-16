from src.model.alat_tani import AlatTani
from src.model.galat import DataTidakValidError


class Traktor(AlatTani):
    """Alat pertanian berupa traktor yang membutuhkan operator."""

    ONGKOS_OPERATOR_HARIAN = 100_000

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        tenaga_kuda: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if tenaga_kuda <= 0:
            raise DataTidakValidError("Tenaga kuda harus lebih dari 0.")

        self._tenaga_kuda = tenaga_kuda

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung ongkos operator berdasarkan lama sewa."""
        return self.ONGKOS_OPERATOR_HARIAN * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat pemakaian traktor."""
        return "Harus disertai operator."

    def keterangan(self) -> str:
        """Menampilkan keterangan khusus traktor."""
        return (
            f"{super().keterangan()} Â· "
            f"{self._tenaga_kuda} HP Â· termasuk operator"
        )

