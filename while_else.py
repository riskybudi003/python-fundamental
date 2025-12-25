# mencari password yang benar dengan batas percobaan 

password_benar = "budi"
percobaan = 0
max_percobaan = 3

while percobaan < max_percobaan:
    password = input("Masukan password : ")
    percobaan += 1
    
    if password == password_benar:
        print("Login berhasul")
        continue
    else:
        print("Password salah silahkan coba lagi", max_percobaan - percobaan)
else:
    print("terlalu banyak percobaan, Akses ditolak")