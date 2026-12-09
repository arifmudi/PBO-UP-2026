# Refleksi P06

Pada praktikum P06, saya mempelajari konsep pewarisan (*inheritance*) dan method khusus (*special methods*) pada Python.

Saya memahami bahwa `super().__init__()` digunakan untuk memanggil konstruktor kelas induk agar atribut yang diwariskan dapat diinisialisasi dengan benar.

Saya juga mempelajari hubungan antara `__eq__` dan `__hash__`. Jika sebuah kelas mendefinisikan `__eq__`, aturan hash perlu diperhatikan agar objek dapat digunakan secara konsisten dalam koleksi seperti `set` dan `dict`.

Hal yang masih perlu saya pelajari adalah menentukan kapan hubungan antarkelas lebih tepat menggunakan pewarisan atau komposisi.

Melalui praktikum ini, saya belajar bahwa penggunaan pewarisan harus didasarkan pada hubungan antarobjek dan tanggung jawab kelas, bukan hanya karena terdapat kemiripan atribut atau method.