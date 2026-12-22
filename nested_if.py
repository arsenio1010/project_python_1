nilai = int(input("Masukkan nilai ujian Anda: "))

if nilai < 0 or nilai > 100:
    print("Nilai tidak valid (harus 0-100)")
elif nilai >= 60:
    print("Anda lulus!")
    if nilai == 100:
        print("Sempurna YAY!!!!")
else:
    print("Anda belum lulus")

# username = input("Masukkan username: ")
# password = input("Masukkan passowrd: ")
# if username == "admin":
#     if password == "123":
#         print("Login success.")
#     else:
#         print("Login failed.")
# else:
#     print("User and password cannot be found.")

# umur = int(input("Masukkan umur Anda: "))
# print(umur)

#try and except
# try:
#     umur = int(input("Masukkan umur: "))
#     print("Umur Anda:", umur)
# except ValueError:
#     print("The input must be a whole number: ")