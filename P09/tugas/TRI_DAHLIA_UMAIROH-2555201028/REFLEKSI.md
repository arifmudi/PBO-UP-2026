# Refleksi Praktikum P09

Pada praktikum P09, saya mempelajari penggunaan Abstract Base Class (ABC), Protocol, dan Enum dalam pemrograman berorientasi objek. Saya memahami bahwa ABC digunakan ketika beberapa kelas memang memiliki hubungan pewarisan dan harus mengimplementasikan method tertentu. Sementara itu, Protocol memungkinkan kelas yang tidak memiliki hubungan pewarisan untuk memenuhi kontrak yang sama berdasarkan struktur atribut dan method-nya.

Saya juga mempelajari bahwa penggunaan Enum dapat membatasi nilai status agar tidak terjadi kesalahan penulisan seperti penggunaan teks biasa. Pada proyek P09, saya menerapkan `StatusSewa` untuk mengatur keadaan transaksi penyewaan.

Kesulitan yang saya alami adalah memahami perbedaan kontrak nominal dan kontrak struktural serta menyesuaikan pengujian lama setelah `AlatTani` dijadikan kelas abstrak. Saya mengatasinya dengan memeriksa kembali implementasi kelas turunan dan menjalankan pytest serta mypy.

Dari praktikum ini, saya memahami bahwa desain program yang baik tidak hanya harus menghasilkan keluaran yang benar, tetapi juga memiliki struktur yang jelas, kontrak yang tepat, dan pengujian yang memadai. Saya masih perlu memperdalam cara memastikan bahwa kelas yang memenuhi Protocol secara struktural juga memiliki perilaku yang sesuai dengan tujuan sistem.