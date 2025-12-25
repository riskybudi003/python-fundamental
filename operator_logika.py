umur = int(input("Masukan umur : "))
punya_sim = input("sudah punya sim?(ya / tidak)")

if umur >= 17 and punya_sim == "ya":
    print("Boleh mengendarai motor")
else:
    print("Tidak boleh mengendarai motor")