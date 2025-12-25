# urutan prioritas dari tinggi ke rendah ketika di eksekusi (precendece)

#  ** Pangkat
# *, /, //, % 
# +, -
# Perbandingan
# not
# and
# or

a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)

print(a // b)
print(a % b)

print(10 % 2)
print(11 % 2)

a = 2
b = 3
c = 6

print(b ** c)

# operator assignment

a = 10
print("X awal: ", a)

a -= 3
print("x setelah -= adalah ", a)

a += 5
print("x setelah += 5:", a)

a *= 2
print("x setelah *= adalah ", a)

a /= 4
print("x setelah //= adalah ", a)

# operator perbandingan

print(a > b)
print(a < b)
print(a >= b)
print(a <= b)
print(a == b)
print(a != b)

print("=============")

nama1 = "Budi"
nama2 = "Elva"
nama3 = "Budi"
angka1 = 5
angka2 = 10
angka3 = 10


print(nama1 == nama2)
print(nama1 == nama3)
print(nama1 != nama3)

print(angka1 > angka2)
print(angka2 < angka3)
print(angka1 != angka1)

print("==============")
# Operator Logika

umur = 22

print(umur > 18 and umur < 30)

hari = "senin"

print(hari == "sabtu" or hari == "senin")

aktif = True
print(not aktif)


print("==============")
# operator string

nama_depan = "Risky"
nama_belakang = "Budi"
nama_lengkap = nama_depan + " " + nama_belakang
print(nama_lengkap)

kata = "Hello"
print(kata * 4)

garis = "="
print(garis * 20)

kalimat = "Belajar Pemrograman Python"
print("Belajar" in kalimat)
print("Flutter" in kalimat)