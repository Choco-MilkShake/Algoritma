warehouse_layout = [
    ["P", " ", " ", "P"], # Row 0
    [" ", " ", "P", " "], # Row 1
    [" ", "P", " ", " "]  # Row 2
]

# 1. Start your main while loop
while True:
    print("\n--- Warehouse Inventory System ---")
    print("Commands: 'display', 'stock', 'exit'")
    
    command = input("Enter your command: ").lower()

    # 3. Handle the commands
    if command == 'display':
        print("\nWarehouse Layout:")
        print("---------------------------")      
        for i, row in enumerate(warehouse_layout): #Loop untuk setiap row
            print(f"Row {i}:", end=" ")
            for shelf in row: #Loop untuk setiap row di tingkat shelf
                if shelf == "P":
                    print("[P]", end=" ")
                else:
                    print("[ ]", end=" ")
            print()

    elif command == 'stock':
        print("\nStock a new pallet:")
        row_num = int(input("Masukkan Row yang ingin dituju (0-2): "))
        shelf_num = int(input("Masukkan nomor shelf yang ingin diisi (0-3): "))
            #Cek error
        if row_num < 0 or row_num >= len(warehouse_layout) or shelf_num < 0 or shelf_num >= len(warehouse_layout[row_num]):
            print("Nomor lantai atau kamar tidak valid.")
        elif warehouse_layout[row_num][shelf_num] == " ":
            warehouse_layout[row_num][shelf_num] = "P"
            print(f"Shelf di row {row_num}, nomor {shelf_num} berhasil diisi!")
        else:
            print("Maaf, shelf tersebut sudah terisi.")
        
    elif command == 'exit':
        print('Stocking barang berhasil, sampai jumpa kembali!')
        break

    else:
        print("Invalid command. Please try again.")
