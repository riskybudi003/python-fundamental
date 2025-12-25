# def app_tebak_angka():
#     import random
#     angka_acak = random.randint(1, 10)
#     maksimal_tebakan = 3
#     tebakan = 0
#     while tebakan < maksimal_tebakan:
#         tebakan += 1
        
#         try:
#             angka_user = int(input("Masukan angka: "))
            
#             if angka_user > angka_acak:
#                 print("Angka terlalu besar")
#             elif angka_user < angka_acak:
#                 print("Angka terlalu kecil")
#             else:
#                 print("Selamat, angka benar")
#                 break
#         except ValueError:
#             print("Error masukan angka yang valid")
#     else:
#         print("Kamu telah melewati maksimal tebakan anda")
#         print("Angka acak adalah", angka_acak)
        
#     input("Enter untuk lanjut")
    
    

# def app_menu():
#     while True:
#         print("=== PROGRAM TEBAK ANGKA SEDERHANA ===")
#         print("1. Tebak angka")
#         print("2. Keluar")
#         print("=== PROGRAM TEBAK ANGKA SEDERHANA ===")
        
#         try:
#             pilihan = int(input("Pilihan : "))
            
#             if pilihan == 1:
#                 app_tebak_angka()
#             elif pilihan == 2:
#                 print("PROGRAM TEBAK ANGKA SELESAI")
#                 break
#             else:
#                 print("Error: Pilihan tidak valid, Pilih 1 / 2") 
#         except ValueError:
#                 print("Error: Masukan angka valid")
            
# app_menu()

# Clean code 

def app_tebak_angka():
    import random
    import os
    
    angka_acak = random.randint(1, 10)
    maksimal_tebakan = 3
    tebakan = 0
    
    while tebakan < maksimal_tebakan:
        tebakan += 1
        kesempatan_tersisa = maksimal_tebakan - tebakan + 1
        
        try:
            angka_user = int(input(f"Masukan angka (1-10), kesempatan ke-{tebakan}: "))
            
            if angka_user < 1 or angka_user > 10:
                print("Error: Angka harus antara 1-10!")
                tebakan -= 1  # Tidak menghitung sebagai tebakan
                continue
                
            if angka_user > angka_acak:
                print(f"Angka terlalu besar! Sisa {kesempatan_tersisa} kesempatan")
            elif angka_user < angka_acak:
                print(f"Angka terlalu kecil! Sisa {kesempatan_tersisa} kesempatan")
            else:
                print(f"🎉 Selamat! Angka benar di tebakan ke-{tebakan}!")
                break
        except ValueError:
            print("Error: Masukkan angka yang valid!")
            tebakan -= 1  # Tidak menghitung sebagai tebakan
            continue
    else:
        print(f"\n❌ Kamu telah melewati maksimal tebakan ({maksimal_tebakan}x)")
        print(f"Angka yang benar adalah: {angka_acak}")
        
    input("\nTekan Enter untuk kembali ke menu...")
    

def app_menu():
    import os
    
    while True:
        # Clear screen (opsional)
        # os.system('cls' if os.name == 'nt' else 'clear')
        
        print("\n" + "="*40)
        print("   PROGRAM TEBAK ANGKA SEDERHANA")
        print("="*40)
        print("1. Tebak angka (1-10)")
        print("2. Keluar")
        print("="*40)
        
        try:
            pilihan = int(input("Pilihan: "))
            
            if pilihan == 1:
                app_tebak_angka()
            elif pilihan == 2:
                print("\n✅ Terima kasih telah bermain!")
                break
            else:
                print("❌ Error: Pilihan tidak valid! Pilih 1 atau 2.")
        except ValueError:
            print("❌ Error: Masukkan angka yang valid!")
            
app_menu()