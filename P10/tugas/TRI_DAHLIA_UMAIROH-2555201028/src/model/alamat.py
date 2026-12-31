from dataclasses import dataclass

from .galat import DataTidakValidError


@dataclass(frozen=True)
class Alamat:
    """Menyimpan alamat lengkap penyewa."""

    dusun: str
    desa: str
    kecamatan: str

    def __post_init__(self) -> None:
        if not self.desa.strip():
            raise DataTidakValidError("Desa tidak boleh kosong.")
        if not self.kecamatan.strip():
            raise DataTidakValidError("Kecamatan tidak boleh kosong.")

    def lengkap(self) -> str:
        return f"Dusun {self.dusun}, Desa {self.desa}, Kecamatan {self.kecamatan}"

    def singkat(self) -> str:
        return f"{self.desa}, {self.kecamatan}"

