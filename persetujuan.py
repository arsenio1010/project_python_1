usia = int(input("Masukkan usai Anda: "))
persetujuan = input("Ada persetujuan orang tua? Y/N:", )
if usia >= 17 and persetujuan.strip().lower() == "y":
    print("Boleh mendaftar")
else:
    print("Belum memenuhi syarat")