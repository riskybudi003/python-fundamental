# Kontrol alur program


# Pernyataan IF
angka = int(input("Masukan angka: "))


if angka > 0:
    print("Bilangan Positif")
    
if angka < 0:
    print("Bilangan Negatif")
    
if angka == 0:
    print("NOL")
    
# Pernyataan IF ELSE
print("=================")

nilai = int(input("Masukan Nilai: "))


if nilai >= 75:
    print("Lulus")
else:
    print("Tidak Lulus")

# Pertnyataan ELSE IF / elif

nilaiujian = int(input("Masukan nilai ujian : "))

if nilaiujian >= 90:
    print("Grade A")
elif nilaiujian >= 80:
    print("Grade B")
elif nilaiujian >= 70:
    print("Grade C")
else:
    print("Grade D")
