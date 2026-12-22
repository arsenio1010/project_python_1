# project 1 tentang kasir

data_produk = {}
data_customer = []
data_supplier = []


def menu():
    """Menampilkan menu utama program kasir."""
    print("\n=======================")
    print("     PROGRAM KASIR     ")
    print("=======================")
    print("1. Masukkan kategori produk")
    print("2. Masukkan data produk / harga / stok")
    print("3. Masukkan data customer")
    print("4. Lihat data")
    print("5. Penjualan")
    print("6. Pembelian")
    print("7. Keluar")
    print("=======================")


def input_angka(pesan, minimal=0):
    """Meminta input bilangan bulat yang valid dan >= minimal."""
    while True:
        try:
            nilai = int(input(pesan))
            if nilai < minimal:
                print(f"Input harus minimal {minimal}!")
                continue
            return nilai
        except ValueError:
            print("Input tidak valid! Masukkan angka yang benar.")


def tambah_kategori():
    """Menu 1: Menambahkan kategori produk baru."""
    kategori = input("Masukkan nama kategori produk: ").strip()
    if not kategori:
        print("Nama kategori tidak boleh kosong!")
        return

    # Cek duplikat tanpa membedakan huruf besar/kecil
    for kat in data_produk:
        if kat.lower() == kategori.lower():
            print(f"Kategori '{kat}' sudah ada!")
            return

    data_produk[kategori] = []
    print(f"Kategori '{kategori}' berhasil ditambahkan.")


def pilih_kategori():
    """Meminta pengguna memilih kategori yang tersedia."""
    if not data_produk:
        print("Belum ada kategori! Silakan masukkan kategori produk terlebih dahulu (Menu 1).")
        return None

    daftar_kategori = list(data_produk.keys())
    print("\nPilih kategori produk:")
    for idx, kat in enumerate(daftar_kategori, start=1):
        print(f"{idx}. {kat}")

    pilihan = input_angka("Nomor kategori: ", minimal=1)
    if pilihan > len(daftar_kategori):
        print("Nomor kategori tidak ditemukan!")
        return None

    return daftar_kategori[pilihan - 1]


def pilih_produk():
    """Meminta pengguna memilih kategori lalu produk di dalamnya."""
    kategori = pilih_kategori()
    if kategori is None:
        return None, None

    produk_list = data_produk[kategori]
    if not produk_list:
        print(f"Belum ada produk di kategori '{kategori}'.")
        return None, None

    print(f"\nPilih produk di kategori '{kategori}':")
    for idx, item in enumerate(produk_list, start=1):
        print(f"{idx}. {item['nama']} | Harga: Rp{item['harga']:,} | Stok: {item['stok']}")

    pilihan = input_angka("Nomor produk: ", minimal=1)
    if pilihan > len(produk_list):
        print("Nomor produk tidak ditemukan!")
        return None, None

    return kategori, produk_list[pilihan - 1]


def tambah_produk():
    """Menu 2: Menambahkan data produk (nama, harga, stok) ke kategori."""
    kategori_terpilih = pilih_kategori()
    if kategori_terpilih is None:
        return

    nama = input("Masukkan nama produk: ").strip()
    if not nama:
        print("Nama produk tidak boleh kosong!")
        return

    harga = input_angka("Masukkan harga produk: ", minimal=0)
    stok = input_angka("Masukkan stok produk: ", minimal=0)

    data_produk[kategori_terpilih].append({
        "nama": nama,
        "harga": harga,
        "stok": stok,
    })
    print(f"Produk '{nama}' berhasil ditambahkan ke kategori '{kategori_terpilih}'.")


def tambah_customer():
    """Menu 3: Menambahkan data customer baru."""
    nama = input("Masukkan nama customer: ").strip()
    if not nama:
        print("Nama customer tidak boleh kosong!")
        return

    no_hp = input("Masukkan nomor HP customer: ").strip()
    if not no_hp:
        print("Nomor HP tidak boleh kosong!")
        return

    # Cek duplikat berdasarkan nomor HP
    for cust in data_customer:
        if cust["no_hp"] == no_hp:
            print(f"Customer dengan nomor HP '{no_hp}' sudah terdaftar ({cust['nama']})!")
            return

    alamat = input("Masukkan alamat customer (opsional): ").strip() or "-"

    data_customer.append({
        "nama": nama,
        "no_hp": no_hp,
        "alamat": alamat,
    })
    print(f"Customer '{nama}' berhasil ditambahkan.")


def pilih_customer():
    """Meminta pengguna memilih customer untuk transaksi (opsional)."""
    if not data_customer:
        return None

    print("\nPilih customer:")
    print("0. Umum (bukan member)")
    for idx, cust in enumerate(data_customer, start=1):
        print(f"{idx}. {cust['nama']} | HP: {cust['no_hp']}")

    pilihan = input_angka("Nomor customer: ", minimal=0)
    if pilihan == 0:
        return None
    if pilihan > len(data_customer):
        print("Nomor customer tidak ditemukan! Transaksi dicatat sebagai Umum.")
        return None

    return data_customer[pilihan - 1]


def pilih_atau_tambah_supplier():
    """Memilih supplier yang sudah ada atau menambahkan supplier baru saat pembelian."""
    if data_supplier:
        print("\nPilih supplier:")
        print("0. Tambah supplier baru")
        for idx, sup in enumerate(data_supplier, start=1):
            print(f"{idx}. {sup['nama']} | HP: {sup['no_hp']}")

        pilihan = input_angka("Nomor supplier: ", minimal=0)
        if pilihan > 0:
            if pilihan > len(data_supplier):
                print("Nomor supplier tidak ditemukan!")
                return None
            return data_supplier[pilihan - 1]

    print("\n-- Tambah Supplier Baru --")
    nama = input("Masukkan nama supplier: ").strip()
    if not nama:
        print("Nama supplier tidak boleh kosong!")
        return None

    # Cek duplikat berdasarkan nama supplier
    for sup in data_supplier:
        if sup["nama"].lower() == nama.lower():
            print(f"Supplier '{sup['nama']}' sudah terdaftar. Menggunakan data yang ada.")
            return sup

    no_hp = input("Masukkan nomor HP supplier (opsional): ").strip() or "-"
    alamat = input("Masukkan alamat supplier (opsional): ").strip() or "-"

    supplier_baru = {
        "nama": nama,
        "no_hp": no_hp,
        "alamat": alamat,
    }
    data_supplier.append(supplier_baru)
    print(f"Supplier '{nama}' berhasil ditambahkan.")
    return supplier_baru


def lihat_data():
    """Menu 4: Menampilkan seluruh data produk, customer, dan supplier."""
    if not data_produk:
        print("\nBelum ada data kategori maupun produk.")
    else:
        print("\n=== DAFTAR PRODUK ===")
        for kategori, produk_list in data_produk.items():
            print(f"\nKategori: {kategori}")
            if not produk_list:
                print("  (Belum ada produk)")
            else:
                for idx, item in enumerate(produk_list, start=1):
                    print(
                        f"  {idx}. {item['nama']} | "
                        f"Harga: Rp{item['harga']:,} | "
                        f"Stok: {item['stok']}"
                    )

    print("\n=== DAFTAR CUSTOMER ===")
    if not data_customer:
        print("  (Belum ada data customer)")
    else:
        for idx, cust in enumerate(data_customer, start=1):
            print(
                f"  {idx}. {cust['nama']} | "
                f"HP: {cust['no_hp']} | "
                f"Alamat: {cust['alamat']}"
            )

    print("\n=== DAFTAR SUPPLIER ===")
    if not data_supplier:
        print("  (Belum ada data supplier)")
    else:
        for idx, sup in enumerate(data_supplier, start=1):
            print(
                f"  {idx}. {sup['nama']} | "
                f"HP: {sup['no_hp']} | "
                f"Alamat: {sup['alamat']}"
            )


def penjualan():
    """Menu 5: Transaksi penjualan produk (mengurangi stok)."""
    kategori, item = pilih_produk()
    if item is None:
        return

    if item["stok"] <= 0:
        print(f"Stok produk '{item['nama']}' habis!")
        return

    jumlah = input_angka("Masukkan jumlah terjual: ", minimal=1)
    if jumlah > item["stok"]:
        print(f"Stok tidak mencukupi! Stok tersedia: {item['stok']}")
        return

    customer = pilih_customer()
    nama_customer = customer["nama"] if customer else "Umum"

    item["stok"] -= jumlah
    total = item["harga"] * jumlah
    print("\n--- STRUK PENJUALAN ---")
    print(f"Customer   : {nama_customer}")
    print(f"Kategori   : {kategori}")
    print(f"Produk     : {item['nama']}")
    print(f"Jumlah     : {jumlah}")
    print(f"Harga      : Rp{item['harga']:,}")
    print(f"Total      : Rp{total:,}")
    print(f"Sisa stok  : {item['stok']}")


def pembelian():
    """Menu 6: Transaksi pembelian/restok produk (menambah stok)."""
    kategori, item = pilih_produk()
    if item is None:
        return

    supplier = pilih_atau_tambah_supplier()
    if supplier is None:
        return

    jumlah = input_angka("Masukkan jumlah pembelian (stok masuk): ", minimal=1)
    item["stok"] += jumlah
    total = item["harga"] * jumlah
    print("\n--- DATA PEMBELIAN ---")
    print(f"Supplier   : {supplier['nama']}")
    print(f"Kategori   : {kategori}")
    print(f"Produk     : {item['nama']}")
    print(f"Jumlah     : {jumlah}")
    print(f"Total nilai: Rp{total:,}")
    print(f"Stok baru  : {item['stok']}")


def main():
    while True:
        menu()
        pilihan = input("Pilih menu (1-7): ").strip()

        if pilihan == "1":
            tambah_kategori()
        elif pilihan == "2":
            tambah_produk()
        elif pilihan == "3":
            tambah_customer()
        elif pilihan == "4":
            lihat_data()
        elif pilihan == "5":
            penjualan()
        elif pilihan == "6":
            pembelian()
        elif pilihan == "7":
            print("Terima kasih telah menggunakan program kasir!")
            break
        else:
            print("Pilihan tidak valid! Silakan pilih angka 1 sampai 7.")


if __name__ == "__main__":
    main()