def rata2():
    total = 0
    banyak_nilai = 0
    while True:
        nilai = float(input('masukkan nilai anda (masukkan angka 0 utk mengakhiri) : '))
        total = total + nilai
        banyak_nilai += 1
        if nilai == 0:
            break

    hasil = (total/(banyak_nilai-1))
    print(f'nilai rata-rata anda adalah : {hasil}')
    return hasil

rata2()