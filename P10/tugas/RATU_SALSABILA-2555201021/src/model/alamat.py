"""Objek nilai untuk menyimpan alamat penyewa."""

from dataclasses import dataclass

from src.model.galat import DataTidakValid

@dataclass(frozen=True)
class Alamat:
    """Menyimpan alamat penyewa sebagai objek nilai yang tidak dapat diubah."""

    dusun: str
    desa: str
    kecamatan: str

    def __post_init__(self) -> None:
        if not self.desa.strip():
            raise DataTidakValid("Desa tidak boleh kosong.")
        if not self.kecamatan.strip():
            raise DataTidakValid("Kecamatan tidak boleh kosong.")

    def lengkap(self) -> str:
        return (
            f"Dusun {self.dusun}, Desa {self.desa}, "
            f"Kecamatan {self.kecamatan}"
        )

    def singkat(self) -> str:
        return f"Desa {self.desa}, Kecamatan {self.kecamatan}"