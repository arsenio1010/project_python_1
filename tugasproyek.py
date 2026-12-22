# APLIKASI BUKU KONTAK SEDERHANA

kategori_kontak = ("Keluarga", "Teman", "Guru")
daftar_kontak = []

def tampilkan_menu():
    print("=== APLIKASI BUKU KONTAK ===")
    print("1. Tambah kontak")
    print("2. Tampilkan semua kontak")
    print("3. Cari kontak")
    print("4. Hapus kontak")
    print("5. Ubah nomor telepon")
    print("6. Jumlah per Kategori")
    print("7. Keluar")

def tambah_kontak():
    nama = input("Nama: ").strip()
    telepon = input("Nomor telepon: ").strip()
    if nama == "" or telepon == "":
        print("Nama dan nomor telepon wajib diisi.")
        return

    if not telepon.isdigit():
        print("Nomor telepon hanya boleh berisi angka.")
        return

    for kontak in daftar_kontak:
        if kontak["telepon"] == telepon:
            print("Nomor telepon sudah terdaftar.")
            return

    print("Kategori:", ", ".join(kategori_kontak))
    kategori = input("Masukkan kategori: ").strip().title()
    if kategori not in kategori_kontak:
        print("Kategori tidak tersedia. Kontak tidak disimpan.")
        return

    kontak_baru = {
        "nama": nama,
        "telepon": telepon,
        "kategori": kategori
    }
    daftar_kontak.append(kontak_baru)
    print("Kontak berhasil ditambahkan.")

def tampilkan_kontak():
    if len(daftar_kontak) == 0:
        print("Belum ada kontak.")
        return
    print("\n--- DAFTAR KONTAK ---")
    data_urut = sorted(daftar_kontak, key=lambda k: k["nama"].lower())
    for nomor, kontak in enumerate(daftar_kontak, start=1):
        print(f"{nomor}. {kontak['nama']} | "
              f"{kontak['telepon']} | {kontak['kategori']}")
    print(f"Total kontak: {len(daftar_kontak)}")

def cari_kontak():
    kata_kunci = input("Nama yang dicari: ").strip().lower()
    ditemukan = False
    for kontak in daftar_kontak:
        if kata_kunci in kontak["nama"].lower():
            print(kontak["nama"], "-", kontak["telepon"],
                  "-", kontak["kategori"])
            ditemukan = True
    if not ditemukan:
        print("Kontak tidak ditemukan.")

def hapus_kontak():
    nama = input("Nama kontak yang dihapus: ").strip().lower()
    for kontak in daftar_kontak:
        if kontak["nama"].lower() == nama:
            daftar_kontak.remove(kontak)
            print("Kontak berhasil dihapus.")
            return
    print("Kontak tidak ditemukan.")

def ubah_kontak():
    telepon = input("Nomor kontak yang ingin diubah: ").strip()
    for kontak in daftar_kontak:
        if kontak["telepon"] == telepon:
            telepon_baru = input("Nomor telepon baru: ").strip()
            if not telepon_baru.isdigit():
                print("Nomor hanya boleh berisi angka.")
                return
            for kontak_lain in daftar_kontak:
                if kontak_lain["telepon"] == telepon_baru:
                    print("Nomor telepon sudah terdaftar.")
                    return
            kontak["telepon"] = telepon_baru
            print("Nomor berhasil diubah.")
            return
    print("Kontak belum ditambahkan.")

def jumlah_per_kategori():
    print("\n--- JUMLAH KONTAK PER KATEGORI ---")
    for kategori in sorted(kategori_kontak):
        hitung = 0
        for kontak in daftar_kontak:
            if kontak["kategori"] == kategori:
                hitung += 1
        print(f"{kategori}: {hitung}")

while True:
    tampilkan_menu()
    pilihan = input("Pilih menu (1-7): ").strip()
    if pilihan == "1":
        tambah_kontak()
    elif pilihan == "2":
        tampilkan_kontak()
    elif pilihan == "3":
        cari_kontak()
    elif pilihan == "4":
        hapus_kontak()
    elif pilihan == "5":
        ubah_kontak()
    elif pilihan == "6":
        jumlah_per_kategori()
    elif pilihan == "7":
        print("Terima kasih. Program selesai.")
        break
    else:
        print("Pilihan tidak valid.")