nama = "Budi"
umur = 22

pesan = "Nama " + nama + ", umur " + str(umur)
print(len(pesan))
print(len(nama))


nama = "Python"

print(nama[0])
print(nama[1])
print(nama[2])

print(nama[-1])
print(nama[-2])
print(nama[-3])

print("=============")

name = 'Python'

print(name[:]) # dari awal sampai akhir
print(name[0:3]) # dari index 0 - 3
print(name[2:]) # dari index 2 - akhir

print("=============")

# method String

nama = "Budi"
print(nama)
nama_upper = nama.upper()
print(nama_upper)
nama_lower = nama.lower()
print(nama_lower)

nama = "risky budi mulyana"
nama_title = nama.title()
print(nama_title)
nama_capitalized = nama.capitalize()
print(nama_capitalized)

nama = " Budi "
print(nama)
nama_strip = nama.strip()
print(nama_strip)

kalimat = "I love tery"
kalimat_baru = kalimat.replace("tery", "Elva")
print(kalimat_baru)

nama = "Risky Budi Mulyana"
jumlah_kata = nama.count("u")
print(jumlah_kata)

kalimat = "Python Programming"
posisi = kalimat.find("Programming")
print(posisi)

kalimat = "Baris pertama\nbaris kedua"
print(kalimat)

kalimat = "Nama:\tbudi\numur:\t22"
print(kalimat)

lokasi = "C:\\\\Users\\budi\\desktop"
print(lokasi)

kalimat = "budi berkata \"Hello\" "
print(kalimat)

# String interpolation / f-string
nama = "Budi"
umur = 22
kota = "Tangerang"

profile = f"Nama:\t{nama}\nUmur:\t{umur}\nTinggal Di\t{kota}"
print(profile)

profile_lama = "Nama" + nama + ", Umur ", str(umur) + " Tinggal Di" + kota 
print(profile_lama)

# f-string dengan expression
harga = 50000
jumlah = 40

total = f"jumlah total {harga * jumlah}"
print(total)

nama = "risky Budi"
salam = f"Halo {nama.upper()}"
print(salam)