def ambil_soal():
    with open("bank_soal.txt", "r") as file:
        soal_asli = []
        for line in file:
            soal_asli.append(line.strip())
    return soal_asli

def buat_soal():
    soal_asli = ambil_soal()
    
    # acak soal
    import random
    random.shuffle(soal_asli)
    
    soal_ujian = []
    for i in range(10):
        soal = soal_asli[i] # pertanyaan|jawaban1, jawaban2, jawaban3, jawaban4
        data = soal.split("|") # {"Pertanyaan", "jawaban1, jawaban2, jawaban3, jawaban4"}
        
        pertanyaan = data[0] # pertanyaan
        semua_jawaban = data[1] # jawaban1, jawaban2, jawaban3, jawaban4
        
        jawaban = semua_jawaban.split(",") # [jawaban1, jawaban2, jawaban3, jawaban4]
        jawaban_benar = jawaban[0] # jawaban benar
        # acak jawaban
        random.shuffle(jawaban) # [jawaban3, jawaban1, jawaban4, jawaban2]
        
        soal_ujian.append({
            "pertanyaan": pertanyaan,
            "jawaban": jawaban,
            "jawaban_benar": jawaban_benar
        })
        
    return soal_ujian

def app_ujian():
    soal_ujian = buat_soal()
    opsi = ["A", "B", "C", "D"]
    
    jawaban_benar = 0
    jawaban_salah = 0
    
    for i in range(len(soal_ujian)):
        soal = soal_ujian[i]
        print("Pertanyaan", i + 1, ":", soal["pertanyaan"])
        print("Jawaban : ")
        
        for j in range(len(soal["jawaban"])):
            jawaban = soal["jawaban"][j]
            print(opsi[j], ".", jawaban)
        while True:  
            jawaban_user = input("Jawaban Anda (A/B/C/D) : ").upper()
            if jawaban_user in opsi:
                break
            else:
                print("Input tidak valid. Silakan masukkan A, B, C, atau D.")
                
        jawaban_user_index = opsi.index(jawaban_user)
        jawaban_asli_user = soal["jawaban"][jawaban_user_index]
                
        if jawaban_asli_user == soal["jawaban_benar"]:
            print("Jawaban Anda benar!")
            jawaban_benar += 1
        else:
            print("Jawaban Anda salah!")
            jawaban_salah += 1
            
        
           

app_ujian()

     

