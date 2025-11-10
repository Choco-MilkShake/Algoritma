total = 0
banyak_nilai = 0
while True:
    nilai = float(input('masukkan nilai anda (masukkan angka 0 utk mengakhiri) : '))
    if nilai == 0:
        break
    total = total + nilai
    banyak_nilai += 1

hasil = (total/banyak_nilai)
print(f'nilai rata-rata anda adalah : {hasil}')