#Menghitung estimasi keuntungan penjualan
#Masing-masing komponen
nama = input("Apa Nama Produk: ")
modal = float(input("Berapa Harga Modal per Barang: "))
jual = float(input("Berapa Harga Jual per Barang: "))
jumlah = int(input("Berapa Jumlah Barang Terjual: "))
#Rumus
#Total Modal = Modal × Jumlah Barang
#Total Penjualan = Harga Jual × Jumlah Barang
#Keuntungan = Total Penjualan - Total Modal
tm = float(modal*jumlah)
tp = float(jual*jumlah)
untung = float(tp-tm)
print("Jumlah keuntungan",nama ,"adalah: Rp.", untung)