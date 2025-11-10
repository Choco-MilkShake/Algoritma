a = 0
hasil = 0
kali = 0

n = int(input('anda ingin berapa banyak angka ganjil? '))
for i in range(n):
    a = 1 + (kali*2)
    kali = kali + 1
    hasil = hasil + a

print(f'jumlah dari {n} angka ganjil dari 1 hingga seterusnya adalah {hasil}.')