# kata = "python"
# print(kata[0])
# # print(kata[1])

# kata = "pemrograman"
# print(kata[0:2])

# garis = "=" * 30
# print(garis)

# kata = "nio"
# for i in range(5):
#     print(kata)

#Mengubah string menjadi upper dan lower
# teks = "nio"
# print(teks.upper()[0],teks.lower()[1:3])

# garis = "=" * 20
# toko = "    TOKO MAJU JAYA      "
# nama = "buku"
# harga = int(input("Harga: "))
# jumlah = int(input("Jumlah: "))
# total = harga * jumlah
# x = "   TERIMA KASIH       "

# print(garis)
# print(toko.upper())
# print(garis)
# print("Nama Barang:", nama)
# print("Harga:", harga)
# print("Jumlah:", jumlah)
# print("Total:", total)
# print(garis)
# print(x)
# print(garis)

# kalimat = "Andi,Budi,Citra,Dewi"
# daftar_nama = kalimat.split(",")
# print(daftar_nama)
# print(daftar_nama[0])

# nama = ["Andi", "Budi", "Citra"]
# hasil = " | ".join(nama)
# print(hasil)


# data_nama = "andi, budi, citra, dewi"
# daftar_nama = data_nama.split(",")
 
# nama_rapi = []
# for nama in daftar_nama:
#     nama_rapi.append(nama.strip().title())
 
# hasil = " | ".join(nama_rapi)
# print("Daftar nama:", hasil)
# print("Jumlah nama:", len(nama_rapi))

# nama = "Rina"
# nilai = 92
# print(f"Nama siswa: {nama}")
# print(f"Nilai akhir: {nilai}")
# print(f"Status: {'Lulus' if nilai >= 75 else 'Belum lulus'}")

# nama = input("Masukkan nama Anda: ")
# nilai = float(input("Masukkan nilai Anda: "))
# if 0 <= nilai <= 100:
#     print(f"Nama siswa: {nama}")
#     print(f"Nilai: {nilai}")
#     print(f"Status: {'A' if nilai >= 70 else 'B' if nilai >= 60 else 'F'}")
# else:
#     print("N/A")

print("================================")
print("      APLIKASI BIODATA          ")
print("================================")
 
nama_input = input("Nama lengkap: ")
kelas = input("Kelas: ").strip().upper()
jurusan = input("Jurusan: ").strip().upper()
nomor = input("Nomor Anda: ")

# Bersihkan spasi dan rapikan nama
nama = " ".join(nama_input.split()).title()
kata_nama = nama.split()
check = str.isdigit(nomor)
if check is "TRUE" continue:
else:
    break

print("\n========== HASIL BIODATA ==========")
print(f"Nama       : {nama}")
print(f"Kelas      : {kelas}")
print(f"Jurusan    : {jurusan}")
print(f"Nomor Telp : {check}")
print(f"Jumlah karakter: {len(nama)}")
print(f"Jumlah kata    : {len(kata_nama)}")

print("\nRincian kata pada nama:")
for nomor, kata in enumerate(kata_nama, start=1):
    print(f"{nomor}. {kata}")

cari = input("\nCari kata dalam nama: ").strip().title()

if cari in kata_nama:
    print(f"Kata '{cari}' ditemukan dalam nama.")
else:
    print(f"Kata '{cari}' tidak ditemukan.")

print("===================================")