# kategori = ("Keluarga", "Teman", "Guru")
# kontak_orang =[
#     {"nama" : "Nadia", "telepon" : "08111" ,"Status" : kategori[1]},
#     {"nama" : "Pak Andi", "telepon" : "08222" ,"Status" : kategori[2]}
# ]
    
# for nomor, orang in enumerate(kontak_orang, start=1):
#     print(nomor, orang["nama"], "-" ,orang["Status"])

daftar_siswa = [
    {"nama": "Lia", "kelas": 5, "nilai": 88},
]
nama_baru = input("nama: ")
kelas_baru = int(input("kelas: "))
nilai_baru = int(input("nilai: "))

daftar_siswa.append({
    "nama": nama_baru,
    "kelas": kelas_baru,
    "nilai": nilai_baru,
})
daftar_siswa[0]["nilai"] = 92

for data in daftar_siswa:
    print(data)