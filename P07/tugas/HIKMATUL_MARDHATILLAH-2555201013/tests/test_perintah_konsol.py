"""Pengujian perintah konsol."""

from src.ui.perintah_konsol import jalankan_perintah


def test_perintah_daftar() -> None:
    assert jalankan_perintah("daftar") == "Menampilkan daftar alat."


def test_perintah_total() -> None:
    assert jalankan_perintah("total") == "Menampilkan total biaya."


def test_perintah_keluar() -> None:
    assert jalankan_perintah("keluar") == "Program selesai."


def test_perintah_tidak_dikenal() -> None:
    assert jalankan_perintah("xyz") == "Perintah tidak dikenal."


def test_perintah_tidak_peduli_huruf() -> None:
    assert jalankan_perintah(" DAFTAR ") == "Menampilkan daftar alat."

def test_perintah_kosong() -> None:
    assert jalankan_perintah("") == "Perintah tidak dikenal."


def test_perintah_spasi_saja() -> None:
    assert jalankan_perintah("   ") == "Perintah tidak dikenal."


def test_perintah_total_huruf_besar() -> None:
    assert jalankan_perintah("TOTAL") == "Menampilkan total biaya."


def test_perintah_keluar_dengan_spasi() -> None:
    assert jalankan_perintah(" keluar ") == "Program selesai."

def test_perintah_bantuan() -> None:
    assert jalankan_perintah("bantuan") == "Perintah: daftar, total, keluar, bantuan."


def test_perintah_asing_satu() -> None:
    assert jalankan_perintah("hapus") == "Perintah tidak dikenal."


def test_perintah_asing_dua() -> None:
    assert jalankan_perintah("simpan") == "Perintah tidak dikenal."


def test_perintah_asing_tiga() -> None:
    assert jalankan_perintah("mulai") == "Perintah tidak dikenal."


def test_perintah_asing_empat() -> None:
    assert jalankan_perintah("cetak") == "Perintah tidak dikenal."


def test_perintah_asing_lima() -> None:
    assert jalankan_perintah("daftar alat") == "Perintah tidak dikenal."
