def sapa_nama(nama):
    print("Hello", nama)
    print("Selamt datang!!!")
    
sapa_nama("Budi")

def luaspersegi(panjang, lebar):
    luas = panjang * lebar
    print("Luas persegi : ", luas)
    
luaspersegi(10, 5)
luaspersegi(5,5)

def hitung_luas_lingkaran(radius):
    pi = 3.14159
    luas = pi * radius * radius
    return luas

luas1 = hitung_luas_lingkaran(5)
luas2 = hitung_luas_lingkaran(10)

print("Luas lingkaran radius 5 ", luas1)
print("Luas lingkaran radius 10 ", luas2)

def sapa(nama, sapaan="Hello"):
    print(sapaan, nama)
    
print("Budi")
print("Risky, Hi")
print("Elva, Hi")

def perkenalan(nama, umur, kota):
    print("Nama:", nama)
    print("Umur:", umur)
    print("Asal:", kota)
    print("========")
    
perkenalan("Budi", 22, "Tangerang")

perkenalan(kota="Bandung", umur=22, nama="elva")
perkenalan(umur=23, kota="Malang", nama="elvaretha")


def buat_profile(nama, umur, kota="Tangerang", pekerjaan="Belum bekerja"):
    print(f"==== Hele {nama} ====")
    print(f"Umur: {umur} tahun")
    print(f"Kota: {kota}")
    print(f"pekerjaan: {pekerjaan}")
    print()
    
    
# Local Variable
def fungsi_test():
    x = 10
    y = 10
    result = x + y
    print("Nilai x adalah : ", result)

x = 100
fungsi_test()
print(x)

# Global variabe
    
nama_global = "Budi"

def tampilkan_nama():
    print("Nama", nama_global)
    
def ubah_nama():
    global nama_global
    nama_global = "Risky"
    
tampilkan_nama()
ubah_nama()
tampilkan_nama()    
     
# function dictionary

def cetak_list(*list):
    for item in list:
        print(item)
        
cetak_list(1,2,3,4,5)

def cetak_dictionary(**dict):
    for key, value in dict.items():
        print(key, value)
    
cetak_dictionary(nama="Budi", umur=22, kota="tangerang")
    
    
    
    
    