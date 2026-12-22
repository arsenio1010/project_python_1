try:
    x = int(input("masukkan angka: "))
    print(x)
except ValueError:
    print("Bukkan angka")
finally:
    print("program berjalan lancar")