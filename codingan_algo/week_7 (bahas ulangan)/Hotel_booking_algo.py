hotel_rooms = [
    [" ", "X", " ", " ", "X"],  # Lantai 0
    [" ", " ", " ", " ", " "],  # Lantai 1
    ["X", " ", " ", "X", " "]   # Lantai 2
]

while True:
    print("\n--- Pradita Hotel Manager ---")
    print("Perintah yang tersedia: 'display', 'book', 'exit'")
    
    #input pengguna
    command = input("Masukkan perintah: ").lower()

    #denah hotel
    if command == 'display':
        print("\nStatus Kamar Hotel:")
        print("---------------------------")
        
        for i, floor in enumerate(hotel_rooms, start=1): #Loop untuk setiap lantai
            print(f"Lantai {i}:", end=" ")
            for room in floor: #Loop untuk setiap kamar di lantai
                if room == "X":
                    print("[X]", end=" ")
                else:
                    print("[ ]", end=" ")
            print()

    elif command == 'book':
        print("\n=== Pemesanan Kamar Baru ===")
        floor_num = int(input("Masukkan nomor lantai (1-3): "))
        room_num = int(input("Masukkan nomor kamar (1-5): "))
            #Cek error
        if floor_num < 1 or floor_num > len(hotel_rooms) or room_num < 1 or room_num > len(hotel_rooms[floor_num]):
            print("Nomor lantai atau kamar tidak valid.")
            continue
            #Cek  kamar kosong
        if hotel_rooms[floor_num][room_num] == " ":
            hotel_rooms[floor_num][room_num] = "X"
            print(f"Kamar di lantai {floor_num}, nomor {room_num} berhasil dipesan!")
        else:
            print("Maaf, kamar tersebut sudah terisi.")

    elif command == 'exit':
        print("Terima kasih telah menggunakan Pradita Hotel Manager!")
        break
    else:
        print("Perintah tidak valid. Silakan coba lagi.")
