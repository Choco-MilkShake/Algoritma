def bintang(n):
    if n == 0:
        return ""
    else:
        print('*', end='')
        return bintang(n - 1)

jumlah = int(input('Anda mau berapa bintang? '))
print(bintang(jumlah))