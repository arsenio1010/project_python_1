# server = {
#     "Andi",
#     "Budi",
#     "Citra",
#     "Dina",
#     "Farhan"
# }

# keuangan = {
#     "Citra",
#     "Dina",
#     "Eka",
#     "Farhan",
#     "Gina"
# }

# def cek_akses():
#     semua = server.union(keuangan)
#     print("Semua karyawan:", semua)
#     print("Memiliki akses ke kedua server", server.intersection(keuangan))
#     print("Yang memiliki akses ke server", server.difference(keuangan))
#     print("Yang memiliki akses ke keuangan saja", keuangan.difference(server))

# cek_akses()

garuda = {
"Jakarta",
"Surabaya",
"Bali",
"Makassar",
"Medan"
}
lion = {
"Jakarta",
"Bandung",
"Bali",
"Yogyakarta",
"Medan"
}

def cek_akses():
    semua = lion.union(garuda)
    print("Semua kota tujuan: ", semua)
    sama = lion.intersection(garuda)
    print("Kota tujuan yang dimiliki kedua maskapai: ",semua)
    hanya_garuda = garuda.difference(lion)
    print("Kota yang hanya dimiliki Garuda: ",hanya_garuda)
    hanya_lion = lion.difference(garuda)
    print("Kota yang hanya dimiliki Lion Air ",hanya_lion)
    jmlh_lion = len(lion)
    print("jumlah hasil lion",jmlh_lion)
    jmlh_garuda = len(garuda)
    print("jumlah hasil garuda",jmlh_garuda)
cek_akses()