class Barang:
    def __init__(self, nama_barang, harga, jumlah):
        self.nama_barang = nama_barang
        self.harga = harga
        self.jumlah = jumlah

    def hitung_total(self):
        return self.harga * self.jumlah

    def tampilkan_info(self):
        print(f"Nama Barang : {self.nama_barang}")
        print(f"Harga       : Rp{self.harga}")
        print(f"Jumlah      : {self.jumlah}")
        print(f"Total Harga : Rp{self.hitung_total()}")
        print("-" * 30)
