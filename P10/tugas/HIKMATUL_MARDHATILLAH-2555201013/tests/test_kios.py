"""Pengujian untuk kelas Kios pada Tugas 4 P10."""

import pytest
from src.model.galat_kios import (
    AturanKiosError,
    BarisProdukRusak,
    DataKiosTidakValid,
    FormatHargaTidakValid,
    HargaProdukTidakValid,
    KiosError,
    KodeProdukTidakValid,
    MarginKeuntunganTidakWajarError,
    NamaProdukTidakValid,
)
from src.model.kios import Kios
from src.model.penerjemah_galat import terjemahkan_galat


def test_membuat_produk_valid() -> None:
    produk = Kios("BR-01", "Beras", 10_000, 11_000)
    assert produk.kode == "BR-01"
    assert produk.nama == "Beras"


def test_harga_beli_dan_jual() -> None:
    produk = Kios("GL-01", "Gula", 15_000, 17_000)
    assert produk.harga_beli == 15_000
    assert produk.harga_jual == 17_000


def test_margin_minimum_diterima() -> None:
    assert Kios.harga_jual_wajar(10_000, 11_000) is True


def test_harga_jual_di_bawah_margin_ditolak() -> None:
    assert Kios.harga_jual_wajar(10_000, 10_999) is False


def test_harga_beli_nol_ditolak() -> None:
    with pytest.raises(HargaProdukTidakValid):
        Kios("BR-02", "Beras", 0, 11_000)


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios("   ", "Beras", 10_000, 11_000)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(NamaProdukTidakValid):
        Kios("BR-03", "   ", 10_000, 11_000)


def test_harga_jual_tidak_wajar_ditolak() -> None:
    with pytest.raises(MarginKeuntunganTidakWajarError):
        Kios("BR-04", "Beras", 10_000, 10_500)


def test_harga_jual_melebihi_batas_ditolak() -> None:
    with pytest.raises(HargaProdukTidakValid):
        Kios("BR-05", "Beras", 10_000, 100_000_001)


def test_baris_csv_valid() -> None:
    produk = Kios.dari_baris_csv("BR-06;Beras;10000;11000")
    assert produk.kode == "BR-06"
    assert produk.harga_jual == 11_000


def test_baris_csv_bagian_tidak_lengkap_ditolak() -> None:
    with pytest.raises(BarisProdukRusak):
        Kios.dari_baris_csv("BR-07;Beras;10000")


def test_baris_csv_harga_bukan_angka_ditolak() -> None:
    with pytest.raises(BarisProdukRusak):
        Kios.dari_baris_csv("BR-08;Beras;sepuluh ribu;11000")


def test_pencacah_bertambah_sesuai_selisih() -> None:
    awal = Kios.jumlah_terdaftar()
    Kios("BR-09", "Beras", 10_000, 11_000)
    Kios("GL-02", "Gula", 15_000, 17_000)
    assert Kios.jumlah_terdaftar() == awal + 2


def test_format_keterangan() -> None:
    produk = Kios("MG-01", "Minyak Goreng", 15_000, 17_000)
    hasil = produk.keterangan()
    assert "MG-01" in hasil
    assert "Minyak Goreng" in hasil
    assert "Rp17.000" in hasil


def test_baca_rupiah_berhasil() -> None:
    assert Kios.baca_rupiah("Rp10.000") == 10_000


def test_baca_rupiah_menyimpan_penyebab_asli() -> None:
    with pytest.raises(FormatHargaTidakValid) as hasil:
        Kios.baca_rupiah("sepuluh ribu")

    assert isinstance(hasil.value.__cause__, ValueError)


def test_csv_menyimpan_penyebab_galat_harga() -> None:
    with pytest.raises(BarisProdukRusak) as hasil:
        Kios.dari_baris_csv("BR-10;Beras;tidak valid;11000")

    assert isinstance(hasil.value.__cause__, FormatHargaTidakValid)


def test_ubah_harga_valid() -> None:
    produk = Kios("BR-11", "Beras", 10_000, 11_000)
    produk.ubah_harga(12_000, 13_200)

    assert produk.harga_beli == 12_000
    assert produk.harga_jual == 13_200


def test_ubah_harga_tidak_wajar_ditolak() -> None:
    produk = Kios("BR-12", "Beras", 10_000, 11_000)

    with pytest.raises(MarginKeuntunganTidakWajarError):
        produk.ubah_harga(12_000, 12_500)

    assert produk.harga_beli == 10_000
    assert produk.harga_jual == 11_000


def test_transaksi_gagal_dibatalkan_seluruhnya() -> None:
    produk = Kios("BR-13", "Beras", 10_000, 11_000)

    with pytest.raises(MarginKeuntunganTidakWajarError), produk.transaksi() as transaksi:
        transaksi.ubah_harga(12_000, 13_200)
        transaksi.ubah_harga(15_000, 15_500)

    assert produk.harga_beli == 10_000
    assert produk.harga_jual == 11_000


def test_transaksi_berhasil_menyimpan_perubahan() -> None:
    produk = Kios("BR-14", "Beras", 10_000, 11_000)

    with produk.transaksi() as transaksi:
        transaksi.ubah_harga(12_000, 13_200)

    assert produk.harga_beli == 12_000
    assert produk.harga_jual == 13_200


def test_cabang_galat_dapat_dipisahkan() -> None:
    assert issubclass(DataKiosTidakValid, ValueError)
    assert not issubclass(AturanKiosError, ValueError)
    assert issubclass(DataKiosTidakValid, KiosError)
    assert issubclass(AturanKiosError, KiosError)


def test_penerjemah_galat_khusus() -> None:
    pesan = terjemahkan_galat(KodeProdukTidakValid("kode kosong"))
    assert pesan == "Kode produk harus diisi dengan benar."


def test_penerjemah_galat_umum() -> None:
    pesan = terjemahkan_galat(KiosError("kesalahan"))
    assert pesan == "Terjadi kesalahan dalam pengelolaan Kios."


def test_penerjemah_galat_tidak_dikenali() -> None:
    pesan = terjemahkan_galat(RuntimeError("kesalahan"))
    assert pesan == "Terjadi kesalahan yang tidak dikenali."
