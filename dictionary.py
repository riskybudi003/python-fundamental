# Dictionary dengan data 

siswa = {
    "nama": "Budi",
    "umur": 22,
    "Kelas": "12TKR1"
    
}

# Mengubah nilai

siswa["nama"] = "Risky"
print(siswa)

# Menghapus data

del siswa["kelas"]
print(siswa)

# Mengiterasi 

for key in siswa:
    print(key, ":", siswa[key])
    
# Mengitterasi menggunakan value

for key, value in siswa.items():
    print(key, "=", value)