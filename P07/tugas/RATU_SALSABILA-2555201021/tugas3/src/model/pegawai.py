"""Kelas induk untuk pegawai instansi di Kabupaten Kampar."""


class Pegawai:
    """Kelas dasar yang mewakili seorang pegawai."""

    def __init__(self, nip: str, nama: str, gaji_pokok: int) -> None:
        if not nip:
            raise ValueError("NIP tidak boleh kosong")
        if not nama:
            raise ValueError("Nama tidak boleh kosong")
        if gaji_pokok <= 0:
            raise ValueError("Gaji pokok harus lebih dari nol")

        self._nip = nip
        self._nama = nama
        self._gaji_pokok = gaji_pokok

    @property
    def nip(self) -> str:
        """Mengembalikan NIP pegawai."""
        return self._nip

    @property
    def nama(self) -> str:
        """Mengembalikan nama pegawai."""
        return self._nama

    @property
    def gaji_pokok(self) -> int:
        """Mengembalikan gaji pokok pegawai."""
        return self._gaji_pokok

    def hitung_penghasilan(self, jumlah_bulan: int) -> int:
        """Menghitung penghasilan berdasarkan jumlah bulan."""
        if jumlah_bulan <= 0:
            raise ValueError("Jumlah bulan harus lebih dari nol")

        return self._gaji_pokok * jumlah_bulan

    def __str__(self) -> str:
        return f"{self._nama} (NIP: {self._nip})"

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"nip={self._nip!r}, "
            f"nama={self._nama!r}, "
            f"gaji_pokok={self._gaji_pokok!r})"
        )

    def __eq__(self, lain: object) -> bool:
        if isinstance(lain, Pegawai):
            return self._nip == lain._nip
        return False

    def __hash__(self) -> int:
        return hash(self._nip)