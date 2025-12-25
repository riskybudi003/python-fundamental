def app_pejumlahan():
    print("=== PROGRAM PEJUMLAHAN ===")
    angka1 = int(input("Input angka1 : "))
    angka2 = int(input("input angka2 : "))
    hasil = angka1 + angka2
    print("hasil pejumlahan", hasil)
    print("=== Program pejumlahan Selesai ===")
    input("Enter untuk lanjut")
    
def app_pengurangan():
    print("=== PROGRAM PENGURANGAN ===")
    angka1 = int(input("Input angka1 : "))
    angka2 = int(input("input angka2 : "))
    hasil = angka1 - angka2
    print("hasil Pengurangan", hasil)
    print("=== Program Pengurangan Selesai ===")
    input("Enter untuk lanjut")

def app_perkalian():
    print("=== PROGRAM PERKALIAN ===")
    angka1 = int(input("Input angka1 : "))
    angka2 = int(input("input angka2 : "))
    hasil = angka1 * angka2
    print("hasil Perkalian", hasil)
    print("=== Program Perkalian Selesai ===")
    input("Enter untuk lanjut")

def app_pembagian():
    print("=== PROGRAM PEMBAGIAN ===")
    angka1 = int(input("Input angka1 : "))
    angka2 = int(input("input angka2 : "))
    hasil = angka1 / angka2
    print("hasil Pembagian", hasil)
    print("=== Program Pembagian Selesai ===")
    input("Enter untuk lanjut")


def app_menu():
    while True:
        print("=== PROGRAM KALKULATOR SEDERHANA ===")
        print("1. Penjumlahan")
        print("2. Pengurangan")
        print("3. Perkalian")
        print("4. Pembagian")
        print("5. Keluar")
        print("=== PROGRAM KALKULATOR SEDERHANA ===")
        
        pilihan = int(input("Pilihan: "))
        
        if pilihan == 1:
            app_pejumlahan()
        elif pilihan == 2:
            app_pengurangan()
        elif pilihan == 3:
            app_perkalian()
        elif pilihan == 4:
            app_pembagian()
        elif pilihan == 5:
            print("=== KELUAR ===")
            break
        
app_menu()
        
        
# CODE CLEAN 

def input_angka(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("input harus berupa angka")
            
def hitung(operasi):
    print(f"=== PROGRAM {operasi.upper()} ===")
    angka1 = input_angka("input angka 1: ")
    angka2 = input_angka("input angka 2: ")
    
    if operasi == "penjumlahan":
        hasil = angka1 + angka2
    elif operasi == "pengurangan":
        hasil = angka1 - angka2
    elif operasi == "perkalian":
        hasil = angka1 * angka2
    elif  operasi == "pembagian":
        if angka2 == 0:
            print("tidak bisa dibagi dengan 0")
            return
        hasil = angka1 / angka2

    print("Hasil: ", hasil)
    input("Enter untuk lanjut...")
    
def app_menu():
    while True:
        print("\n=== PROGRAM KALKULATOR SEDERHANA ===")
        print("1. Penjumlahan")
        print("2. Pengurangan")
        print("3. Perkalian")
        print("4. Pembagian")
        print("5. Keluar")

        pilihan = input("Pilihan: ")

        if pilihan == "1":
            hitung("penjumlahan")
        elif pilihan == "2":
            hitung("pengurangan")
        elif pilihan == "3":
            hitung("perkalian")
        elif pilihan == "4":
            hitung("pembagian")
        elif pilihan == "5":
            print("=== KELUAR PROGRAM ===")
            break
        else:
            print("Pilihan tidak valid!")

app_menu()
