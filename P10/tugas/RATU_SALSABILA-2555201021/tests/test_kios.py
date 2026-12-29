
"""Pengujian untuk model Kios pada P10."""

import pytest

from src.model.kios import (
    AturanKiosDilanggar,
    BarisKiosRusak,
    DataKiosTidakValid,
    Kios,
    KiosError,
    KodeProdukTidakValid,
    NamaProdukTidakValid,
    NilaiProdukTidakValid,
    StokTidakMencukupi,
    TarifKiosTidakValid,
    terjemahkan_galat,
)

def buat_kios() -> Kios:
    """Membuat produk contoh untuk pengujian."""
    return Kios("BR001", "Beras", 10_000, 12_000, 20)

def test_kios_menyimpan_data_produk() -> None:
    kios = buat_kios()

    assert kios.kode == "BR001"
    assert kios.nama == "Beras"
    assert kios.harga_beli == 10_000
    assert kios.harga_jual == 12_000
    assert kios.stok == 20

def test_keterangan_produk() -> None:
    kios = buat_kios()

    assert kios.keterangan() == "[BR001] Beras — Rp12.000"

def test_harga_jual_wajar() -> None:
    assert Kios.harga_jual_wajar(10_000, 11_500)

def test_harga_jual_tidak_wajar() -> None:
    assert not Kios.harga_jual_wajar(10_000, 11_000)

def test_format_rupiah() -> None:
    assert Kios.format_rupiah(1_500_000) == "Rp1.500.000"

def test_format_baris_daftar() -> None:
    kios = buat_kios()

    assert "BR001" in kios.baris_daftar()
    assert "Beras" in kios.baris_daftar()

def test_jumlah_produk_terdaftar_bertambah() -> None:
    jumlah_awal = Kios.jumlah_terdaftar()

    buat_kios()

    assert Kios.jumlah_terdaftar() == jumlah_awal + 1

def test_kode_kosong_menghasilkan_galat_khusus() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios("", "Beras", 10_000, 12_000, 20)

def test_nama_kosong_menghasilkan_galat_khusus() -> None:
    with pytest.raises(NamaProdukTidakValid):
        Kios("BR001", "", 10_000, 12_000, 20)

def test_harga_beli_tidak_valid_menghasilkan_galat_tarif() -> None:
    with pytest.raises(TarifKiosTidakValid):
        Kios("BR001", "Beras", 500, 12_000, 20)

def test_harga_jual_tidak_wajar_menghasilkan_galat_tarif() -> None:
    with pytest.raises(TarifKiosTidakValid):
        Kios("BR001", "Beras", 10_000, 10_500, 20)

def test_stok_negatif_menghasilkan_galat_nilai() -> None:
    with pytest.raises(NilaiProdukTidakValid):
        Kios("BR001", "Beras", 10_000, 12_000, -1)

def test_csv_tidak_lengkap_menghasilkan_galat_baris() -> None:
    with pytest.raises(BarisKiosRusak):
        Kios.dari_baris_csv("BR001;Beras;10000")

def test_harga_csv_tidak_valid_menghasilkan_galat_tarif() -> None:
    with pytest.raises(TarifKiosTidakValid):
        Kios.dari_baris_csv("BR001;Beras;abc;12000;20")

def test_baca_rupiah_mempertahankan_penyebab_galat() -> None:
    with pytest.raises(TarifKiosTidakValid) as hasil:
        Kios.baca_rupiah("harga tidak diketahui")

    assert isinstance(hasil.value.__cause__, ValueError)

def test_dua_cabang_galat_dapat_dibedakan() -> None:
    assert issubclass(DataKiosTidakValid, KiosError)
    assert issubclass(DataKiosTidakValid, ValueError)
    assert issubclass(AturanKiosDilanggar, KiosError)
    assert not issubclass(AturanKiosDilanggar, ValueError)

    with pytest.raises(DataKiosTidakValid):
        raise KodeProdukTidakValid("Kode salah.")

    with pytest.raises(AturanKiosDilanggar):
        raise StokTidakMencukupi("Stok habis.")

def test_transaksi_stok_mengembalikan_stok_jika_gagal() -> None:
    kios = buat_kios()
    stok_awal = kios.stok

    with pytest.raises(StokTidakMencukupi):
        with kios.transaksi_stok() as transaksi:
            transaksi.ubah_stok(5)
            transaksi.ubah_stok(-100)

    assert kios.stok == stok_awal

def test_terjemahkan_galat_tarif() -> None:
    pesan = terjemahkan_galat(TarifKiosTidakValid("Harga salah."))

    assert "Tarif tidak valid" in pesan

def test_terjemahkan_galat_data() -> None:
    pesan = terjemahkan_galat(KodeProdukTidakValid("Kode salah."))

    assert "Kode produk tidak valid" in pesan

def test_terjemahkan_galat_aturan_usaha() -> None:
    pesan = terjemahkan_galat(StokTidakMencukupi("Stok habis."))

    assert "Transaksi tidak diizinkan" in pesan

def test_galat_khusus_kios_memiliki_induk_yang_sama() -> None:
    assert issubclass(KodeProdukTidakValid, KiosError)
    assert issubclass(NamaProdukTidakValid, KiosError)
    assert issubclass(NilaiProdukTidakValid, KiosError)
    assert issubclass(TarifKiosTidakValid, KiosError)
    assert issubclass(BarisKiosRusak, KiosError)
    assert issubclass(StokTidakMencukupi, KiosError)