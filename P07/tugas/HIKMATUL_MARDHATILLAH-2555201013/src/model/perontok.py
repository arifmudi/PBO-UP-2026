from src.model.alat_tani import AlatTani


class Perontok(AlatTani):
    """Mesin perontok dengan minimum masa sewa dua hari."""

    MINIMUM_HARI_SEWA = 2

    def biaya_sewa(self, jumlah_hari: int) -> int:
        hari = max(jumlah_hari, self.MINIMUM_HARI_SEWA)
        return super().biaya_sewa(hari)
