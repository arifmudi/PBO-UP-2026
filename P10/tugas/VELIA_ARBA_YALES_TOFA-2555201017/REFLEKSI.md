# Refleksi Pertemuan 10

Pada Pertemuan 10, saya mempelajari bahwa kesalahan dalam program perlu dibedakan berdasarkan penyebabnya. Kesalahan pada bentuk data ditangani melalui cabang `DataTidakValid` yang tetap mewarisi `ValueError`, sedangkan pelanggaran aturan usaha ditangani melalui cabang `AturanUsahaDilanggar`.

Saya menerapkan hierarki tersebut pada model penyewaan alat dan model Kios. Pada model Kios, validasi kode, nama, harga, dan jumlah barang menggunakan exception khusus. Sementara itu, barang yang belum terdaftar dan stok yang tidak mencukupi diperlakukan sebagai pelanggaran aturan usaha.

Saya juga menerapkan `raise ... from` agar penyebab asli kesalahan tetap dapat ditelusuri. Context manager digunakan untuk mengembalikan stok dan riwayat penjualan ke keadaan semula ketika transaksi gagal. Selain itu, fungsi penerjemah galat memberikan pesan yang lebih mudah dipahami oleh pengelola kios.

Dari pengujian, saya memahami pentingnya memilih jenis exception yang tepat, menyusun penanganan dari galat paling khusus ke yang lebih umum, dan memastikan transaksi tidak meninggalkan perubahan sebagian ketika terjadi kegagalan.
