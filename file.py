print("==== SIMPAN DATA NILAI =====")

file = open("nilai_siswa.txt", "w")    #membuat file menggunakan "w"

while True:
    nama = input("Nama siswa (enter untuk selesai): ")
    if nama == "":
        break
    
    nilai = input("Nilai siswa : ")
    
    file.write(nama + "," + nilai + "\n")
    print("Data", nama, "Berhasil disimpan")
    
file.close()
print("=== PROGRAM SELSAI ===")

# Menampilkan nilai menggunakan "r"

print("=== MENAMPILKAN DATA NILAI ===")

file = open("nilai_siswa.txt", "r")

for line in file:
    data = line.strip().split(",")
    print(data[0], ":", data[1])
    
file.close()
print("=== PROGRAM SELESAI ===")


# statement with 
# lebih aman untuk handling error

print("=== MENAMPILKAN DATA NILAI ===")

with open("nilai_siswa.txt", "r") as file:
    for line in file:
        data = line.strip().split(",")
        print(data[0], ":", data[1])
        
print("=== PROGRAM SELESAI ===")

# error handling untuk file
# Gunakan try except untuk handling error

print("=== MENAMPILKAN DATA NILAI ===")

try:
    with open("niali_siswa2.txt", "r") as file:
        for line in file:
            data = line.strip().split(",")
            print(data[0], ":", data[1])
except:
    print("File tidak ditemukan")
print("PROGRAM SELESAI")