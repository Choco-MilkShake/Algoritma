def pert():
    a = int(input('Masukkan angka awal dari sebuah baris aritmetika : '))
    b = int(input('Masukkan angka terakhir baris aritmetika : '))
    n = int(input('Masukkan perbedaan tiap suku dalam baris aritmetika : '))

    total = arit(a,b,n)
    print(f'Hasil dari penjumlahan baris aritmetika tersebut  : {total}')

def arit(a, b, n):
    if a > b:
        return 0
    return a + arit(a + n, b, n)

pert() 