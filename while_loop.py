# mencetak angka 1 sampai 5

angka = 1

while angka <= 5:
    print(angka)
    angka += 1
    
    
password = ""
validasi1 = "password salah"
validasi2 = "password benar"

while password != "12345":
    password = input("Masukan password : ")
    if password != "12345":
        print(validasi1)

print(validasi2)

