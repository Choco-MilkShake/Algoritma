def sum_arithmetic_series_recursive(a, b, n, is_first=True):
    if a > b:
        if not is_first:
            print() 
        return 0

    print(a, end="")

    if a + n <= b:
        print(" + ", end="")
    else:
        pass
    return a + sum_arithmetic_series_recursive(a + n, b, n, is_first=False)


def run_arithmetic_sum():
    """Mengambil input dari user dan menjalankan fungsi rekursif penjumlahan."""
    try:
        print("===== Menghitung Jumlah Deret Aritmetika Rekursif =====")
        
        a = int(input("Masukkan suku pertama (a): "))
        n = int(input("Masukkan beda antar suku (b): "))
        if n <= 0:
            print("Beda (b) harus bilangan bulat positif.")
            return

        b = int(input("Masukkan batas suku terakhir (n): "))

        if a > b:
            print(f"\nSuku pertama ({a}) sudah melebihi batas suku terakhir ({n}).")
            print("Jumlah deret: 0")
            return
            
        print("\n===================================================")
        print("Baris Deret Aritmetika:")
        
        total_sum = sum_arithmetic_series_recursive(a, b, n)
        
        print(f"Hasil Penjumlahan Deret ($S_n$): {total_sum}")
        print("===================================================")
        
    except ValueError:
        print("Input tidak valid. Pastikan semua input adalah bilangan bulat.")

run_arithmetic_sum()