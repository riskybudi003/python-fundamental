hari = input("MASUKAN NAMA HARI : ").lower()

match hari:
    case "senin" | "selasa" | "rabu" | "kamis" | "jumat":
        print("Hari kerja")
    case "sabtu" | "minggu":
        print("Hari Libur")
    case _:
        print("Hari tidak valid")