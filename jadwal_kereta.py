jadwal_kereta = []
jumlah = int(input("Jumlah Jadwal Kereta: "))

for i in range(1, jumlah + 1):
    print(f"Data Kereta {i}")
    kereta = {}
    kereta["Nama Kereta"] = input("Nama Kereta : ")
    kereta["Tujuan"] = input("Kota Tujuan : ")
    kereta["Jam Keberangkatan"] = input("Jam Keberangkatan : ")
    jadwal_kereta.append(kereta)

print("===== JADWAL KERETA =====")
for kereta in jadwal_kereta:
    print("---------------------------")
    print("Nama Kereta          :", kereta["Nama Kereta"])
    print("Tujuan               :", kereta["Tujuan"])
    print("Jam Keberangkatan    :", kereta["Jam Keberangkatan"])