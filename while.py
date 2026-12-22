# angka = 1
 
# while angka <= 5:
#     print("Perulangan ke-", angka)
#     angka +=1

# for angka in range(1, 10):
#     if angka == 5:
#         break
#     print(angka)

# for angka in range(0, 9):
#     if angka == 3:
#         continue
#     print(angka)

# for baris in range(1, 4):
#     for kolom in range(1, 4):
#         print("*", end=" ")
#     print()

# nilai = [80, 90, 75, 85, 95]
 
# total = 0
 
# for n in nilai:
#     print("Nilai:", n)
#     total += n
 
# rata_rata = total / len(nilai)
 
# print("Total nilai:", total)
# print("Rata-rata:", rata_rata)


# n = int(input().strip())
# if n%2 and 6 <= n <= 20:
#     print('Weird')
# else:
#     print('Not Weird')

# while True:
#     print("\n===== MENU =====")
#     print("1. Sapa pengguna")
#     print("2. Tampilkan pesan")
#     print("3. Keluar")
 
#     pilihan = input("Pilih menu: ")
 
#     if pilihan == "1":
#         nama = input("Masukkan nama: ")
#         print("Halo,", nama)
#     elif pilihan == "2":
#         print("Tetap semangat belajar Python!")
#     elif pilihan == "3":
#         print("Program selesai.")
#         break
#     else:
#         print("Pilihan tidak tersedia.")

siswa = ["Andi", "Budi", "Citra", "Dewi"]
 
for nomor in range(len(siswa)):
    print(nomor + 1, siswa[nomor])