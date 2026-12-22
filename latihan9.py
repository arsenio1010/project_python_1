daftar_siswa = [
    {"nama" : "Lia", "kelas" : 5,"nilai" : 88},
]
nama_baru = input("nama: ")
kelas_baru = int(input("kelas: "))
nilai_baru = float(input("nilai: "))

daftar_siswa.append({"nama" : nama_baru, "kelas" : kelas_baru, "nilai" : nilai_baru})
daftar_siswa[0]["nilai"] = 92
for data in daftar_siswa:
    print(data)