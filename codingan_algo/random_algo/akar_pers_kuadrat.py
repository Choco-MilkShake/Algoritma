a = float(input('masukkan nilai A dari Ax^2+Bx+C=0 : '))
b = float(input('masukkan nilai B dari Ax^2+Bx+C=0 :'))
c = float(input('masukkan nilai C dari Ax^2+Bx+C=0 :'))
D = b**2-(4*a*c)
if D > 0:
    print('ini akar real berbeda')
elif D == 0:
    print('ini akar real kembar/sama')
elif D < 0:
    print('ini akar imajiner')