# data_set = "satu, dua, tiga, empat, lima"
# print(set(data_set))

# mhs2 = {"Deni,", "Eko", "Fafa", "Budi"}
# print(mhs2)

# data_set = {1, "abc", False, ("banana", "spaghetti")}
# print("data:", data_set)
# print("len: ", len(data_set))

# buah = {"pisang", "apel", "jeruk"}
# for b in buah:
#     print(b)

# data = {5, 1, 2, 3, 2, 1, 4, 5, 2, 3, 5}
# print(data)

# data = {1, 2, 3, 1, 4, 5, 1, 2, 3, 2, 1, 4, 5, 2, 3, 5, 10, 11, 11, 12}
# print(data)

# warna = {"merah", "biru"}
# warna.add("kuning")
# warna.update(["hitam", "putih"])
# print(warna)

# warna = {"merah", "biru", "kuning"}
# # warna.remove("biru")
# # warna.discard("merah")
# #hapus 2 warna
# warna -= {"merah", "biru"}
# print(warna)

# warna = set(input("Masukkan beberapa warna (pisahkan dengan koma): ").split(","))
# # Bersihkan spasi berlebih di tiap item
# warna = {w.strip() for w in warna}

# hapus = input("Masukkan warna yang ingin dihapus (pisahkan dengan koma): ").strip().lower().split(",")
# warna -= {w.strip() for w in hapus}

# print(warna)

# warna = {"merah", "biru", "kuning"}
# hapus = warna.pop()
# print("Yang ingin dihapus:", hapus)
# print("Sisa: ", warna)

# A = {1, 2, 3}
# B = {3, 4, 5}
# print(A.union(B))
# print(A.intersection(B))
# print(B.difference(A))

# data = ["apel", "jeruk", "mangga", "apel", "apel", "jeruk", "durian", "mangga"]
# unik = set(data)
# jml_duplikat = len(data) - len(unik)
# print(unik)
# print(jml_duplikat)

# terdaftar = {"Tia", "Budi", "Rama", "Sari", "Dina", "Fikri"}
# hadir = {"Tia", "Rama", "Fikri"}
# print(hadir)
# print(terdaftar.difference(hadir))
# print(hadir.difference(terdaftar))

input_user =["Tia", "tia", "BUDI", "budi", "Rama", "rama", "RAMA"]
normal = [nama.lower() for nama in input_user]
print("Normal: ",normal)
user_unik = set(normal)
print("User Unik: ", user_unik)
duplikat = len(normal) - len(user_unik)
print("Jumlah dupliaksi:", duplikat)
user_name_duplikat = {nama for nama in user_unik if normal.count(nama) > 1}
print("Username yang diduplikat:", user_name_duplikat)