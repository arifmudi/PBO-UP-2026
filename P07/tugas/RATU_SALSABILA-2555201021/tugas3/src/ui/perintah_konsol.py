"""Interpreter perintah konsol untuk laporan pegawai."""

from src.model.penyusun_laporan import PenyusunLaporan


class PerintahKonsol:
    """Menerjemahkan perintah pengguna menjadi laporan penghasilan."""

    BANTUAN = (
        "Daftar perintah:\n"
        "bantuan                 - Menampilkan bantuan\n"
        "rekap <bulan>           - Menampilkan rekap penghasilan\n"
        "tertinggi <bulan>       - Pegawai berpenghasilan tertinggi\n"
        "terendah <bulan>        - Pegawai berpenghasilan terendah\n"
        "total <bulan>           - Menampilkan total penghasilan"
    )

    def __init__(self, laporan: PenyusunLaporan) -> None:
        self._laporan = laporan

    def jalankan(self, perintah: str) -> str:
        """Menjalankan perintah berdasarkan bentuk masukan."""
        match perintah.strip().lower().split():
            case []:
                return "Perintah kosong. Ketik 'bantuan'."

            case ["bantuan"] | ["?"]:
                return self.BANTUAN

            case ["rekap", bulan] if bulan.isdigit() and int(bulan) > 0:
                hasil = self._laporan.rekap_penghasilan(int(bulan))
                baris = [
                    f"{nama}: Rp{penghasilan:,}".replace(",", ".")
                    for nama, penghasilan in hasil
                ]
                return "\n".join(baris)

            case ["tertinggi", bulan] if bulan.isdigit() and int(bulan) > 0:
                pegawai = self._laporan.tertinggi(int(bulan))
                penghasilan = pegawai.hitung_penghasilan(int(bulan))
                return (
                    f"Tertinggi: {pegawai.nama} "
                    f"(Rp{penghasilan:,})".replace(",", ".")
                )

            case ["terendah", bulan] if bulan.isdigit() and int(bulan) > 0:
                pegawai = self._laporan.terendah(int(bulan))
                penghasilan = pegawai.hitung_penghasilan(int(bulan))
                return (
                    f"Terendah: {pegawai.nama} "
                    f"(Rp{penghasilan:,})".replace(",", ".")
                )

            case ["total", bulan] if bulan.isdigit() and int(bulan) > 0:
                total = self._laporan.total_penghasilan(int(bulan))
                return f"Total: Rp{total:,}".replace(",", ".")

            case ["rekap", _] | ["tertinggi", _] | ["terendah", _] | ["total", _]:
                return "Jumlah bulan tidak valid."

            case [nama_perintah, *_]:
                return f"Perintah '{nama_perintah}' tidak dikenal."

        return "Format perintah tidak valid."