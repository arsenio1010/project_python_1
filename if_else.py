# umur = int(input("Masukkan umur Anda: "))
# if umur >= 18:
#     print("Anda sudah dewasa.")
# else:
#     print("Anda masih di bawah umumr.")

# suhu = float(input("Masukkan suhu hari Anda: "))
# if suhu >= 36:
#     print("Anda demam")
# else:
#     print("Anda sehat")

# nilai = float(input("Masukkan nilai Anda: "))
# if nilai >= 90:
#     print("A")
# elif nilai >= 80:
#     print("B")
# elif nilai >= 70:
#     print("C")
# elif nilai >= 60:
#     print("D")
# else:
#     print("E")

# angka = int(input("Masukkan angka: "))
# if angka % 2 == 0:
#     print("Genap")
# else:
#     print("Ganjil")

# nilai = float(input("Masukkan nilai Anda: "))
# if nilai < 0 or nilai > 100:
#     print("Error")
# elif nilai >= 90:
#     print("Sangat Baik")
# elif nilai >= 80:
#     print("Baik")
# elif nilai >= 75:
#     print("Cukup")
# else:
#     print("Belum Tuntas")

nama = input("Masukkan nama Anda: ")
kelas = input("Masukkan kelas Anda: ")
#Nilai bi, mtk, dan pro
bi = float(input("Masukkan nilai Bahasa Indonesia Anda: "))
mtk = float(input("Masukkan nilai Matematika Anda: "))
pro = float(input("Masukkan nilai Produckit Anda: "))
#Rata2
rata2 = (bi+mtk+pro)/3
#Predikat
if rata2 < 0 or rata2 > 100:
    print("Error")
elif rata2 >= 90:
    print("Sangat Baik")
elif rata2 >= 80:
    print("Baik")
elif rata2 >= 75:
    print("Cukup")
else:
    print("Belum Tuntas")
print("")