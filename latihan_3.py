# belanja = float(input("Berapa harga total belanja? "))
# if belanja >= 500000:
#     diskon = 0.20
# elif belanja >= 250000:
#     diskon = 0.10
# else:
#     diskon = 1
# x = belanja - (belanja*diskon)
# print("Harga baru adalah", x)

usia = int(input("Berapa usai Anda: "))
pendidikan = input("Apa pendidikan tertinggi Anda: ")
pengalaman = float(input("Berapa lama pengalaman Anda: "))
if usia >= 18 and usia <= 30:
    if pendidikan.strip().upper() == "D3":
        if pengalaman >= 2:
            print("Diterima")
        else:
            print("Cadangan")
    else:
        print("Ditolak, pendidikan Anda tidak sesuai")
else:
    print("Ditolak, umur Anda tidak cukup")