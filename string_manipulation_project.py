def kapital(teks):
    print("\nHasil :", teks.upper())


def kecil(teks):
    print("\nHasil :", teks.lower())


def title(teks):
    print("\nHasil :", teks.title())


def jumlah_karakter(teks):
    print("\nJumlah Karakter :", len(teks))


def jumlah_kata(teks):
    kata = teks.split()
    print("\nJumlah Kata :", len(kata))


def cari_kata(teks):
    cari = input("\nMasukkan kata yang dicari : ")

    if teks.lower().find(cari.lower()) != -1:
        print("Kata ditemukan.")
    else:
        print("Kata tidak ditemukan.")


def ganti_kata(teks):
    lama = input("\nKata yang ingin diganti : ")
    baru = input("Diganti menjadi : ")

    hasil = teks.replace(lama, baru)

    print("\nHasil Baru")
    print(hasil)


def kata_pertama_terakhir(teks):
    kata = teks.split()

    if len(kata) > 0:
        print("\nKata Pertama :", kata[0])
        print("Kata Terakhir :", kata[-1])
    else:
        print("\nTidak ada kata dalam kalimat.")


# Program Utama
teks = input("Masukkan Kalimat : ")

while True:

    print("\n========== SMART TEXT ANALYZER ==========")
    print("1. Huruf Kapital")
    print("2. Huruf Kecil")
    print("3. Title Case")
    print("4. Jumlah Karakter")
    print("5. Jumlah Kata")
    print("6. Cari Kata")
    print("7. Ganti Kata")
    print("8. Kata Pertama & Terakhir")
    print("9. Keluar")
    print("\n")

    pilih = input("Pilih Menu : ")

    if pilih == "1":
        kapital(teks)

    elif pilih == "2":
        kecil(teks)

    elif pilih == "3":
        title(teks)

    elif pilih == "4":
        jumlah_karakter(teks)

    elif pilih == "5":
        jumlah_kata(teks)

    elif pilih == "6":
        cari_kata(teks)

    elif pilih == "7":
        ganti_kata(teks)

    elif pilih == "8":
        kata_pertama_terakhir(teks)

    elif pilih == "9":
        print("Program selesai.")
        break
    else:
        print("Menu tidak tersedia.")