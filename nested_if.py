username = input("Masukan username : ")
password = input("Masukan Password : ")

if username == "Admin":
    if password == "12345":
        print("Login berhasil")
    else :
        print("Password salah")
else :
    print("Username tidak ditemukan")
    