sem = int(input('anda sekarang semester berapa? '))
ipk = float(input('masukkan ipk anda saat ini : '))
eng = float(input('masukkan nilai IELTS anda : '))
if sem >= 4 and ipk >= 3 and eng >= 5.5:
    print('selamat anda menjadi calon peserta olimpiade')
else:
    print('maaf anda belum diterima, coba lagi lain kali')