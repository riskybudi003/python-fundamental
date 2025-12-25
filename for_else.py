# mencari kata

kata = input("MASUKAN KATA : ")
huruf_dicari = input("Cari huruf : ")

for huruf in kata:
    if huruf == huruf_dicari:
        print("Huruf", huruf_dicari, "Ditemukan")
        break
else:
    print("Huruf tidak ditemukan")