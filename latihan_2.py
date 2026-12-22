#Menentukan jumlah BBM
j = int(input("Berapa jarak yang ditempuh: "))
k = int(input("Berapa BBM yang dikonsumsi: "))
h = int(input("Berapa harga BBM per liter: "))

#Jumlah BBM yang digunakan
x = j/k
print("Jumlah BBM yang digunakan: ", x)

#Total biaya BBM
print("Total biaya BBM: ", int(x*h))