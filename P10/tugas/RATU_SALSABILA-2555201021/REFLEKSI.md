# Refleksi P10 – Eksepsi dan Penanganan Kegagalan

## 1. Hal yang Saya Pelajari

Pada praktikum P10, saya mempelajari cara membuat dan menggunakan custom exception untuk menangani kesalahan dalam program SIPALA.

Saya memahami bahwa custom exception membantu membedakan kesalahan data dengan pelanggaran aturan transaksi. Dengan begitu, pesan kesalahan menjadi lebih jelas dan mudah dipahami.

Saya juga mempelajari bahwa urutan penanganan exception harus diperhatikan. Exception yang lebih spesifik perlu ditangani sebelum exception yang lebih umum agar tidak tertangkap oleh cabang yang salah.

## 2. Kesulitan yang Dihadapi

Kesulitan yang saya hadapi adalah memahami hubungan antara exception induk dan exception turunan, terutama ketika menggunakan multiple inheritance.

Saya juga mengalami kegagalan pada beberapa pengujian karena jenis exception yang ditangkap oleh pengujian tidak sesuai dengan exception yang dilemparkan oleh program.

## 3. Cara Mengatasi Kesulitan

Saya memperbaiki jenis exception pada program dan menyesuaikan pengujian agar menangkap exception yang sesuai.

Saya juga menjalankan kembali pengujian untuk memastikan perubahan tidak menyebabkan kesalahan lain.

## 4. Hasil Praktikum

Setelah perbaikan, hasil pemeriksaan program adalah:
- Pytest: 108 pengujian berhasil.
- Mypy: tidak ditemukan masalah pada 34 source files.
- Pemeriksa disiplin PBO profil P10: LOLOS.

## 5. Kesimpulan

Dari praktikum ini, saya memahami bahwa penanganan kesalahan merupakan bagian penting dalam membuat program yang lebih aman dan mudah dirawat. Penggunaan custom exception membuat kesalahan lebih terstruktur dan membantu program memberikan penanganan yang sesuai.