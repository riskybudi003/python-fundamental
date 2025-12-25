# List kosong 

daftar_kosong = []
print(daftar_kosong)

angka = [1,2,3,4,5]
print(angka)

nama = ["budi", "risky", "elva"]
print(nama)

campuran = ["Budi", 22, "Tangerang", 170.0]
print(campuran)

print("===============")

buah = ["apel", "jeruk", "pisang", "mangga"]

print(buah[0])
print(buah[1])
print(buah[2])
print(buah[3])

# Marubah nilai list
warna = ["biru", "merah", "kuning"]  
warna[1] = "orange"
print(warna)

# Manmbah nilai list
buah = ["Pisang", "Mangga"]
buah.append("durian")
print(buah)
buah.insert(2,"buah naga")
print(buah)

# untuk menghapus salah satu nilai
buah.remove("Mangga")
print(buah)

# untukk menghapus index terakhir
buah.pop()
print(buah)

# untuk menghapus nilai berdasarkan nilai 
del buah[0]
print(buah)

print("=============")

buah = ["Markisa", "pisang", "jeruk", "nanas"]
print(len(buah))

# Operator list gabungan 
satu = [1,2,3,4,5]
dua = [6,7,8,9,10]

gabungan = satu + dua
print(gabungan)

banyak_buah = ["Mangga", "Salak", "Melon"]

for buah in banyak_buah:
    print(buah)
    
for i in range(0, len(banyak_buah)):
    print(banyak_buah[i])
    
if "Salak" in banyak_buah:
    print("Ada Salak")
else:
    print("Tidak ada Salak")