def calculate_arithmetic_sum_recursive(a, b, n):
    if a > n:
        return 0
    return a + calculate_arithmetic_sum_recursive(a + b, b, n)

def run_arithmetic_sum_only_simplified():
    """Mengambil input dari user dan menampilkan hasil penjumlahan rekursif."""
    
    print("===== Menghitung Jumlah Deret Aritmetika (Rekursif Saja) =====")
    
    # Mengambil input dari user (tanpa validasi error try/except)
    a = int(input("Masukkan suku pertama (a): "))
    b = int(input("Masukkan beda antar suku (b): "))
    n = int(input("Masukkan batas suku terakhir (n): "))

    # Validasi dasar (beda harus positif)
    if b <= 0:
        print("Beda (b) harus bilangan bulat positif.")
        return

    # Menentukan hasil
    if a > n:
        print(f"\nSuku pertama ({a}) sudah melebihi batas suku terakhir ({n}).")
        total_sum = 0
    else:
        # Panggil fungsi rekursif
        total_sum = calculate_arithmetic_sum_recursive(a, b, n)
        
    print("\n===================================================")
    print(f"Suku Awal (a): {a}")
    print(f"Beda (b): {b}")
    print(f"Batas Akhir (n): {n}")
    print(f"Hasil Penjumlahan Deret ($S_n$): {total_sum}")
    print("===================================================")

# Jalankan program
run_arithmetic_sum_only_simplified()