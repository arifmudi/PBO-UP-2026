"""Pengujian model Kios dan hierarki galat P10."""

import pytest
from src.model.kios import (
    AturanUsahaDilanggar,
    BarisPendataanRusak,
    DataTidakValid,
    HargaModalTidakValid,
    InventarisKios,
    Kios,
    KodeProdukTidakValid,
    MarginTidakTerpenuhi,
    NamaProdukTidakValid,
    ProdukSudahTerdaftar,
    ProdukTidakDitemukan,
    SipalaError,
    StokTidakValid,
    TransaksiTerkunci,
    baca_rupiah,
    pesan_untuk_pemilik,
)


def produk_baru(kode: str = "P001") -> Kios:
    """Membuat produk untuk pengujian."""
    return Kios(kode, "Beras", 10_000, 11_000, 20)


def test_membuat_produk_valid() -> None:
    produk = produk_baru()
    assert produk.kode == "P001"
    assert produk.nama == "Beras"
    assert produk.harga_modal == 10_000
    assert produk.harga_jual == 11_000
    assert produk.stok == 20


def test_pencacah_produk_bertambah() -> None:
    awal = Kios.jumlah_produk_terdaftar()
    produk_baru("P002")
    assert Kios.jumlah_produk_terdaftar() == awal + 1


def test_harga_wajar_menerima_margin_minimum() -> None:
    assert Kios.harga_wajar(10_000, 11_000) is True


def test_harga_wajar_menolak_margin_kurang() -> None:
    assert Kios.harga_wajar(10_000, 10_999) is False


def test_membuat_produk_dari_baris() -> None:
    produk = Kios.dari_baris("P003;Minyak;15000;16500;10")
    assert produk.kode == "P003"
    assert produk.harga_modal == 15_000


def test_format_laporan() -> None:
    laporan = produk_baru().format_laporan()
    assert "P001" in laporan
    assert "Beras" in laporan
    assert "11.000" in laporan


def test_kode_kosong_menghasilkan_galat_tepat() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios("", "Beras", 10_000, 11_000, 20)


def test_nama_kosong_menghasilkan_galat_tepat() -> None:
    with pytest.raises(NamaProdukTidakValid):
        Kios("P004", "", 10_000, 11_000, 20)


def test_harga_modal_nol_menghasilkan_galat_tepat() -> None:
    with pytest.raises(HargaModalTidakValid):
        Kios("P005", "Beras", 0, 11_000, 20)


def test_margin_kurang_menghasilkan_galat_tepat() -> None:
    with pytest.raises(MarginTidakTerpenuhi):
        Kios("P006", "Beras", 10_000, 10_999, 20)


def test_stok_negatif_menghasilkan_galat_tepat() -> None:
    with pytest.raises(StokTidakValid):
        Kios("P007", "Beras", 10_000, 11_000, -1)


def test_jumlah_kolom_salah_menghasilkan_galat_tepat() -> None:
    with pytest.raises(BarisPendataanRusak):
        Kios.dari_baris("P008;Beras;10000;11000")


def test_harga_modal_teks_menghasilkan_galat_tepat() -> None:
    with pytest.raises(HargaModalTidakValid):
        Kios.dari_baris("P009;Beras;sepuluh;11000;20")


def test_stok_teks_menghasilkan_galat_tepat() -> None:
    with pytest.raises(StokTidakValid):
        Kios.dari_baris("P010;Beras;10000;11000;banyak")


def test_baca_rupiah_menyimpan_cause() -> None:
    with pytest.raises(HargaModalTidakValid) as hasil:
        baca_rupiah("sepuluh ribu")
    assert isinstance(hasil.value.__cause__, ValueError)


def test_data_tidak_valid_memiliki_dua_induk() -> None:
    assert issubclass(DataTidakValid, SipalaError)
    assert issubclass(DataTidakValid, ValueError)


def test_aturan_usaha_bukan_value_error() -> None:
    assert issubclass(AturanUsahaDilanggar, SipalaError)
    assert not issubclass(AturanUsahaDilanggar, ValueError)


def test_dua_cabang_dapat_ditangkap_terpisah() -> None:
    with pytest.raises(DataTidakValid):
        raise KodeProdukTidakValid("Kode salah")

    with pytest.raises(AturanUsahaDilanggar):
        raise MarginTidakTerpenuhi("Margin salah")


def test_produk_duplikat_ditolak() -> None:
    inventaris = InventarisKios()
    inventaris.tambah(produk_baru())
    with pytest.raises(ProdukSudahTerdaftar):
        inventaris.tambah(produk_baru())


def test_produk_tidak_ditemukan() -> None:
    inventaris = InventarisKios()
    with pytest.raises(ProdukTidakDitemukan):
        inventaris.ambil("TIDAK-ADA")


def test_transaksi_membatalkan_seluruh_perubahan() -> None:
    inventaris = InventarisKios()
    inventaris.tambah(produk_baru())
    sebelum = inventaris.daftar_kode()

    with pytest.raises(RuntimeError), inventaris.transaksi():
        inventaris.tambah(produk_baru("P099"))
        inventaris.hapus("P001")
        raise RuntimeError("Batalkan transaksi")

    assert inventaris.daftar_kode() == sebelum


def test_transaksi_berhasil_menyimpan_perubahan() -> None:
    inventaris = InventarisKios()
    with inventaris.transaksi():
        inventaris.tambah(produk_baru())
    assert inventaris.daftar_kode() == ("P001",)


def test_transaksi_bersarang_ditolak() -> None:
    inventaris = InventarisKios()
    with inventaris.transaksi(), pytest.raises(TransaksiTerkunci), inventaris.transaksi():
        pass


def test_penerjemah_pesan_galat() -> None:
    pesan = pesan_untuk_pemilik(KodeProdukTidakValid("Kode kosong"))
    assert pesan == "Periksa kembali kode produk."


def test_penerjemah_pesan_galat_umum() -> None:
    assert pesan_untuk_pemilik(Exception("Kesalahan")) == (
        "Terjadi kesalahan yang tidak dikenali."
    )
