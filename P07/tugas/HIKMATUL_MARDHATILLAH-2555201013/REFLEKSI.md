
# Refleksi P07

Pada praktikum P07, saya mempelajari polimorfisme, duck typing, penggunaan `Protocol`, pencocokan pola dengan `match`, dan `singledispatch`. Saya memahami bahwa polimorfisme memungkinkan objek dengan tipe berbeda diproses melalui kontrak method yang sama, tanpa harus memeriksa nama kelasnya satu per satu.

Hal yang paling saya pelajari adalah bahwa program bisa tetap berjalan tanpa galat tetapi menghasilkan perhitungan yang salah. Karena itu, penggunaan cabang `else` sebagai penanganan umum perlu diperhatikan. Saya juga memahami bahwa pemeriksaan tipe dengan `Protocol` dapat menerima objek yang memenuhi kontrak, meskipun objek tersebut tidak mewarisi kelas tertentu.

Dalam pengerjaan, saya menjalankan pemeriksa PBO, mypy, dan pengujian. Hasil akhirnya menunjukkan pemeriksa P07 lolos, mypy tidak menemukan masalah, dan seluruh 73 pengujian berhasil.

Untuk persiapan UTS, saya akan mengulang konsep polimorfisme dan method overriding serta berlatih memprediksi keluaran kode sebelum menjalankannya.
