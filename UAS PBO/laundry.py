# ==============================
# CUSTOM EXCEPTION
# ==============================

class PembayaranKurang(Exception):
    pass


# ==============================
# CLASS PELANGGAN
# ==============================

class Pelanggan:

    def __init__(self, nama, no_hp):
        self.nama = nama
        self.no_hp = no_hp

    # STATIC METHOD
    @staticmethod
    def validasi_hp(no_hp):
        return no_hp.isdigit()

    # POLYMORPHISM
    def hitung_diskon(self, total):
        return 0

    def __str__(self):
        return self.nama


# ==============================
# INHERITANCE
# ==============================

class Member(Pelanggan):

    # POLYMORPHISM
    def hitung_diskon(self, total):
        return total * 10 / 100


# ==============================
# CLASS LAYANAN
# ==============================

class Layanan:

    def __init__(self, nama, harga):
        self.nama = nama
        self.harga = harga

    def hitung_harga(self, berat):
        return self.harga * berat

    def __str__(self):
        return self.nama


# ==============================
# CLASS TRANSAKSI
# ==============================

class Transaksi:

    def __init__(self, pelanggan, layanan, berat):
        self.pelanggan = pelanggan
        self.layanan = layanan
        self.berat = berat

        self.__total = 0

        self.status = "Diterima"

    def hitung_total(self):

        harga = self.layanan.hitung_harga(
            self.berat
        )

        diskon = self.pelanggan.hitung_diskon(
            harga
        )

        self.__total = harga - diskon

        return self.__total

    def get_total(self):
        return self.__total

    def ubah_status(self, status):
        self.status = status


# ==============================
# CLASS PEMBAYARAN
# ==============================

class Pembayaran:

    def __init__(self, transaksi):
        self.transaksi = transaksi

    def bayar(self, uang):

        total = self.transaksi.get_total()

        if uang < total:

            raise PembayaranKurang(
                "Uang pembayaran kurang!"
            )

        return uang - total
