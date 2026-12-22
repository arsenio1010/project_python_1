#Nilai akhir matakuliah
#Masing-masing komponen
tugas = float(input("Nilai tugas: "))
kuis = float(input("Nilai kuis: "))
uts = float(input("Nilai uts: "))
uas = float(input("Nilai uas: "))
#Rumus: Nilai Akhir = (Tugas * 25%) + (Kuis * 15%) + (UTS * 30%) + (UAS * 30%)
na = (tugas*0.25)+(kuis*0.15)+(uts*0.3)+(uas*0.3)
print("Nilai akhir Anda adalah: ", na)