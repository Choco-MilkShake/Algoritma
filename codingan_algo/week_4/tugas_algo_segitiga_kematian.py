while True:
    height = str(input('masukkan tinggi segitiga yang anda inginkan (type "exit" jika ingin keluar) : '))
    if height == "exit":
        print('Goodbye Coder...')
        break
    elif height != 'exit':
        height = int(height)
        for i in range (1, height+1):
            print(' '*(height-i), end='')
#dikurangin i biar ngepas ama garis miring sisinya dan end='' itu biar print selanjutnya di baris yang sama
            print('*'*(2*i-1))