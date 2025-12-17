import models

data_barang = []


def tambah_data():
    nama = input("Masukkan nama barang: ")
    harga = int(input("Masukkan harga barang: "))
    jumlah = int(input("Masukkan jumlah barang: "))

    barang = models.Barang(nama, harga, jumlah)
    data_barang.append(barang)

    print("Data barang berhasil ditambahkan!\n")


def tampilkan_data():
    if not data_barang:
        print("Data barang masih kosong.\n")
    else:
        print("DAFTAR BARANG")
        for barang in data_barang:
            barang.tampilkan_info()


def cari_data():
    cari = input("Masukkan nama barang yang dicari: ")
    ditemukan = False

    for barang in data_barang:
        if barang.nama_barang.lower() == cari.lower():
            barang.tampilkan_info()
            ditemukan = True
            break

    if not ditemukan:
        print("Data tidak ditemukan.\n")


def hapus_data():
    hapus = input("Masukkan nama barang yang akan dihapus: ")

    for barang in data_barang:
        if barang.nama_barang.lower() == hapus.lower():
            data_barang.remove(barang)
            print("Data barang berhasil dihapus.\n")
            return

    print("Data tidak ditemukan.\n")


def simpan_ke_file():
    with open("C:\\Tugas Kuliah\\SEMESTER 1\\Dasar Pemrograman\\File Barang.txt", "w") as file:
        for barang in data_barang:
            file.write(
                f"{barang.nama_barang},{barang.harga},{barang.jumlah},{barang.hitung_total()}\n"
            )
    print("Data berhasil disimpan ke file.\n")


def menu():
    while True:
        print("MENU UTAMA")
        print("1. Tambah data")
        print("2. Tampilkan semua data")
        print("3. Cari data")
        print("4. Hapus data")
        print("5. Simpan ke file")
        print("6. Keluar")

        pilihan = input("Pilih menu (1-6): ")

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            tampilkan_data()
        elif pilihan == "3":
            cari_data()
        elif pilihan == "4":
            hapus_data()
        elif pilihan == "5":
            simpan_ke_file()
        elif pilihan == "6":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak ada.\n")


menu()
