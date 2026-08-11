# SISTEM MANAJEMEN LAUNDRY DAN PEMBAYARAN BERBASIS OOP

## Deskripsi

Sistem Manajemen Laundry dan Pembayaran adalah aplikasi berbasis website
yang dibuat menggunakan bahasa pemrograman Python dan framework Flask.

Aplikasi ini digunakan untuk membantu proses pengelolaan pelanggan,
layanan laundry, transaksi, pembayaran, dan riwayat transaksi.

Aplikasi dibuat dengan menerapkan konsep Object-Oriented Programming (OOP).

## Fitur Aplikasi

Aplikasi memiliki beberapa fitur utama:

1. Dashboard
2. Manajemen pelanggan
3. Penambahan pelanggan Member dan Non-Member
4. Manajemen layanan laundry
5. Pembuatan transaksi
6. Perhitungan total harga laundry
7. Diskon pelanggan Member
8. Pembayaran transaksi
9. Status transaksi
10. Riwayat transaksi

## Konsep OOP yang Digunakan

### 1. Inheritance

Inheritance diterapkan pada class Member yang merupakan turunan
dari class Pelanggan.

```python
class Member(Pelanggan):
    pass