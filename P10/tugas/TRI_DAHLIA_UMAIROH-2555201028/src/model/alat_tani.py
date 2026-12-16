
from abc import ABC, abstractmethod
from typing import Final

from src.model.galat import (
    BarisPendataanRusakError,
    HariTidakValidError,
    TarifTidakValidError,
)


class AlatTani(ABC):
    """Kelas abstrak untuk alat pertanian beserta tarif hariannya."""

    TARIF_MINIMUM: Final[int] = 10_000
    TARIF_MAKSIMUM: Final[int] = 5_000_000
    PERSEN_DENDA_HARIAN: Final[int] = 10
    PEMISAH_BARIS: Final[str] = ";"
    JUMLAH_BAGIAN_BARIS: Final[int] = 3

    _jumlah_terdaftar: int = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        riwayat: list[str] | None = None,
    ) -> None:
        self._kode = kode
        self._nama = nama
        self.tarif_harian = tarif_harian
        self._riwayat = list(riwayat) if riwayat else []
        AlatTani._jumlah_terdaftar += 1

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah objek AlatTani yang sudah dibuat."""
        return cls._jumlah_terdaftar

    @classmethod
    def dari_baris_csv(cls, baris: str) -> AlatTani:
        """Membuat objek alat dari satu baris data CSV."""
        bagian = baris.split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_BAGIAN_BARIS:
            raise BarisPendataanRusakError(
                "Baris harus memiliki 3 bagian."
            )

        kode, nama, tarif = bagian

        try:
            nilai_tarif = int(tarif)
        except ValueError as penyebab:
            raise TarifTidakValidError(
                f"Tarif tidak valid: '{tarif}'"
            ) from penyebab

        if cls is AlatTani:
            from src.model.traktor import Traktor  # noqa: PLC0415

            return Traktor(
                kode.strip(),
                nama.strip(),
                nilai_tarif,
                1,
            )

        return cls(kode.strip(), nama.strip(), nilai_tarif)

    @property
    def kode(self) -> str:
        """Kode alat yang tidak dapat diubah dari luar."""
        return self._kode

    @property
    def nama(self) -> str:
        """Nama alat yang tidak dapat diubah dari luar."""
        return self._nama

    @property
    def tarif_harian(self) -> int:
        """Tarif sewa alat per hari."""
        return self._tarif_harian

    @tarif_harian.setter
    def tarif_harian(self, nilai: int) -> None:
        if not AlatTani.tarif_wajar(nilai):
            raise TarifTidakValidError(
                f"tarif harus antara "
                f"{AlatTani.format_rupiah(AlatTani.TARIF_MINIMUM)} dan "
                f"{AlatTani.format_rupiah(AlatTani.TARIF_MAKSIMUM)}, "
                f"diterima {nilai}"
            )
        self._tarif_harian = nilai

    @staticmethod
    def tarif_wajar(nilai: int) -> bool:
        """Memeriksa kewajaran tarif."""
        return AlatTani.TARIF_MINIMUM <= nilai <= AlatTani.TARIF_MAKSIMUM

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        """Mengubah angka menjadi format rupiah."""
        return "Rp" + f"{nilai:,}".replace(",", ".")

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Membaca tulisan rupiah bergaya Indonesia menjadi bilangan bulat."""
        bersih = (
            teks.strip()
            .replace("Rp", "")
            .replace(".", "")
            .replace(" ", "")
        )
        try:
            return int(bersih)
        except ValueError as penyebab:
            raise TarifTidakValidError(
                f"Tarif tidak dapat dibaca dari '{teks}'"
            ) from penyebab

    @abstractmethod
    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya tambahan sesuai jenis alat."""

    @abstractmethod
    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat pemakaian alat."""

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Memvalidasi jumlah hari sewa."""
        if jumlah_hari < 1:
            raise HariTidakValidError(
                "Lama sewa minimal 1 hari."
            )
        return jumlah_hari

    def keterangan(self) -> str:
        """Mengembalikan keterangan alat."""
        return (
            f"[{self._kode}] {self._nama} â€” "
            f"{self.format_rupiah(self._tarif_harian)}/hari"
        )

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya dasar dan biaya tambahan."""
        hari = self.hari_ditagih(jumlah_hari)
        return (
            self._tarif_harian * hari
            + self.biaya_tambahan(hari)
        )

    def denda_keterlambatan(self, hari_terlambat: int) -> int:
        """Menghitung denda keterlambatan."""
        if hari_terlambat < 0:
            raise HariTidakValidError(
                "Hari terlambat tidak boleh negatif."
            )

        per_hari = (
            self._tarif_harian * AlatTani.PERSEN_DENDA_HARIAN // 100
        )
        return per_hari * hari_terlambat

    def __str__(self) -> str:
        return self.keterangan()

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"kode={self._kode!r}, "
            f"nama={self._nama!r}, "
            f"tarif_harian={self._tarif_harian!r})"
        )

    def __eq__(self, lain: object) -> bool:
        if not isinstance(lain, AlatTani):
            return NotImplemented
        return self._kode == lain._kode

    def __hash__(self) -> int:
        return hash(self._kode)

