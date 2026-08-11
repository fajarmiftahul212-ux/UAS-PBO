from flask import Flask, render_template, request, redirect, url_for, flash

from laundry import (
    Pelanggan,
    Member,
    Layanan,
    Transaksi,
    Pembayaran,
    PembayaranKurang
)

app = Flask(__name__)

app.secret_key = "laundry123"


# ==========================================
# DATA SEMENTARA
# ==========================================

pelanggan_list = []

layanan_list = [
    Layanan("Laundry Reguler", 7000),
    Layanan("Laundry Express", 10000)
]

transaksi_list = []


# ==========================================
# HALAMAN UTAMA / DASHBOARD
# ==========================================

@app.route("/")
def dashboard():

    return render_template(
        "dashboard.html",
        pelanggan=pelanggan_list,
        transaksi=transaksi_list,
        layanan=layanan_list
    )


# ==========================================
# HALAMAN PELANGGAN
# ==========================================

@app.route("/pelanggan")
def pelanggan():

    return render_template(
        "pelanggan.html",
        pelanggan=pelanggan_list
    )


# ==========================================
# TAMBAH PELANGGAN
# ==========================================

@app.route("/pelanggan/tambah", methods=["GET", "POST"])
def tambah_pelanggan():

    if request.method == "POST":

        nama = request.form["nama"]
        no_hp = request.form["no_hp"]
        jenis = request.form["jenis"]

        # Validasi nomor HP
        if not Pelanggan.validasi_hp(no_hp):

            flash("Nomor HP harus berupa angka!")

            return redirect(
                url_for("tambah_pelanggan")
            )

        # Menentukan jenis pelanggan
        if jenis == "Member":

            pelanggan = Member(
                nama,
                no_hp
            )

        else:

            pelanggan = Pelanggan(
                nama,
                no_hp
            )

        pelanggan_list.append(pelanggan)

        flash(
            "Pelanggan berhasil ditambahkan!"
        )

        return redirect(
            url_for("pelanggan")
        )

    return render_template(
        "tambah_pelanggan.html"
    )


# ==========================================
# HALAMAN TRANSAKSI
# ==========================================

@app.route("/transaksi")
def transaksi():

    return render_template(
        "transaksi.html",
        pelanggan=pelanggan_list,
        layanan=layanan_list,
        transaksi=transaksi_list
    )


# ==========================================
# TAMBAH TRANSAKSI
# ==========================================

@app.route(
    "/transaksi/tambah",
    methods=["POST"]
)
def tambah_transaksi():

    try:

        index_pelanggan = int(
            request.form["pelanggan"]
        )

        index_layanan = int(
            request.form["layanan"]
        )

        berat = float(
            request.form["berat"]
        )

        pelanggan = pelanggan_list[
            index_pelanggan
        ]

        layanan = layanan_list[
            index_layanan
        ]

        # Membuat objek transaksi
        transaksi = Transaksi(
            pelanggan,
            layanan,
            berat
        )

        # Menghitung total
        transaksi.hitung_total()

        # Status awal otomatis:
        # Diterima
        transaksi.status = "Diterima"

        transaksi_list.append(
            transaksi
        )

        flash(
            "Transaksi berhasil dibuat!"
        )

    except Exception as e:

        flash(
            f"Terjadi kesalahan: {e}"
        )

    return redirect(
        url_for("transaksi")
    )


# ==========================================
# UBAH STATUS LAUNDRY
# ==========================================

@app.route(
    "/transaksi/status/<int:index>",
    methods=["POST"]
)
def ubah_status(index):

    try:

        status_baru = request.form["status"]

        transaksi = transaksi_list[index]

        transaksi.ubah_status(status_baru)

        flash(
            "Status laundry berhasil diubah!"
        )

    except Exception as e:

        flash(
            f"Terjadi kesalahan: {e}"
        )

    return redirect(
        url_for("transaksi")
    )


# ==========================================
# PEMBAYARAN
# ==========================================

@app.route(
    "/pembayaran/<int:index>",
    methods=["GET", "POST"]
)
def pembayaran(index):

    transaksi = transaksi_list[index]

    if request.method == "POST":

        try:

            uang_input = request.form["uang"].replace(".", "")
            uang = float(uang_input)

            pembayaran = Pembayaran(
                transaksi
            )

            kembalian = pembayaran.bayar(
                uang
            )

            return render_template(
                "pembayaran.html",
                transaksi=transaksi,
                kembalian=kembalian
            )

        except PembayaranKurang as e:

            flash(str(e))

    return render_template(
        "pembayaran.html",
        transaksi=transaksi
    )


# ==========================================
# MENJALANKAN FLASK
# ==========================================

if __name__ == "__main__":

    app.run(debug=True)