"""Pengujian model produk kios UMKM."""

import pytest
from src.model.galat import (
    AturanUsahaDilanggar,
    DataTidakValid,
)
from src.model.kios import (
    DaftarKios,
    Kios,
    ProdukSudahAda,
    terjemahkan_galat,
)


def test_kios_menerima_data_valid() -> None:
    produk = Kios("P001", "Beras", 10_000)

    assert produk.kode == "P001"
    assert produk.nama == "Beras"
    assert produk.harga == 10_000


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(DataTidakValid):
        Kios("", "Beras", 10_000)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(DataTidakValid):
        Kios("P001", "", 10_000)


def test_harga_di_bawah_minimum_ditolak() -> None:
    with pytest.raises(DataTidakValid):
        Kios("P001", "Beras", 999)


def test_harga_di_atas_maksimum_ditolak() -> None:
    with pytest.raises(DataTidakValid):
        Kios("P001", "Beras", 100_000_001)


def test_harga_boolean_ditolak() -> None:
    with pytest.raises(DataTidakValid):
        Kios("P001", "Beras", True)


def test_harga_jual_memakai_margin() -> None:
    produk = Kios("P002", "Gula", 10_000)

    assert produk.harga_jual() == 11_000


def test_harga_wajar_menerima_harga_valid() -> None:
    assert Kios.harga_wajar(10_000)


def test_harga_wajar_menolak_harga_tidak_valid() -> None:
    assert not Kios.harga_wajar(True)
    assert not Kios.harga_wajar(500)


def test_dari_baris_membuat_produk() -> None:
    produk = Kios.dari_baris("P003;Minyak Goreng;15000")

    assert produk.kode == "P003"
    assert produk.nama == "Minyak Goreng"
    assert produk.harga == 15_000


def test_dari_baris_menolak_jumlah_kolom_salah() -> None:
    with pytest.raises(DataTidakValid):
        Kios.dari_baris("P004;Tepung")


def test_dari_baris_mempertahankan_penyebab_galat() -> None:
    with pytest.raises(DataTidakValid) as hasil:
        Kios.dari_baris("P005;Telur;bukan-angka")

    assert isinstance(hasil.value.__cause__, ValueError)


def test_daftar_kios_menambahkan_produk() -> None:
    daftar = DaftarKios()
    produk = Kios("P006", "Kopi", 20_000)

    daftar.tambah(produk)

    assert daftar.jumlah_produk == 1
    assert daftar.cari("P006") is produk


def test_daftar_kios_menolak_produk_ganda() -> None:
    daftar = DaftarKios()
    daftar.tambah(Kios("P007", "Susu", 15_000))

    with pytest.raises(ProdukSudahAda):
        daftar.tambah(Kios("P007", "Susu Baru", 17_000))


def test_daftar_kios_menolak_data_bukan_produk() -> None:
    daftar = DaftarKios()

    with pytest.raises(DataTidakValid):
        daftar.tambah("Bukan produk")  # type: ignore[arg-type]


def test_daftar_kios_menolak_pencarian_produk_tidak_ada() -> None:
    daftar = DaftarKios()

    with pytest.raises(DataTidakValid):
        daftar.cari("TIDAK-ADA")


def test_transaksi_melakukan_rollback_penuh() -> None:
    daftar = DaftarKios()
    produk_awal = Kios("P008", "Sabun", 5_000)
    daftar.tambah(produk_awal)

    jumlah_awal = Kios.jumlah_produk()

    with pytest.raises(ProdukSudahAda), daftar.transaksi():
        produk_baru = Kios("P009", "Sampo", 12_000)
        daftar.tambah(produk_baru)
        daftar.tambah(Kios("P008", "Sabun Duplikat", 6_000))

    assert daftar.jumlah_produk == 1
    assert daftar.cari("P008") is produk_awal
    assert Kios.jumlah_produk() == jumlah_awal


def test_transaksi_berhasil_menyimpan_produk() -> None:
    daftar = DaftarKios()

    with daftar.transaksi():
        daftar.tambah(Kios("P010", "Teh", 8_000))

    assert daftar.jumlah_produk == 1


def test_terjemahkan_galat_menerjemahkan_produk_ganda() -> None:
    daftar = DaftarKios()
    daftar.tambah(Kios("P011", "Mentega", 10_000))

    pesan = terjemahkan_galat(
        lambda: daftar.tambah(Kios("P011", "Mentega Baru", 12_000))
    )

    assert "sudah terdaftar" in pesan


def test_terjemahkan_galat_menerjemahkan_data_tidak_valid() -> None:
    pesan = terjemahkan_galat(
        lambda: Kios("", "Beras", 10_000)
    )

    assert "Data produk tidak valid" in pesan


def test_terjemahkan_galat_menerjemahkan_galat_umum() -> None:
    pesan = terjemahkan_galat(
        lambda: 1 / 0
    )

    assert "kesalahan yang tidak terduga" in pesan


def test_terjemahkan_galat_saat_operasi_berhasil() -> None:
    pesan = terjemahkan_galat(
        lambda: Kios("P012", "Air Mineral", 3_000)
    )

    assert pesan == "Operasi berhasil."


def test_produk_sudah_ada_termasuk_galat_aturan_usaha() -> None:
    assert issubclass(ProdukSudahAda, AturanUsahaDilanggar)
