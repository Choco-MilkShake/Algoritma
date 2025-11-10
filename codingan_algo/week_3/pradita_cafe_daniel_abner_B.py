print('selamat datang di cafe Pradita!!')
name = input("what's your name??? ")
print("\t--- Our Menu ---")
print("1:\tCoffee Latte \t(Rp.30.000)")
print("2:\tCappuccino\t(Rp.35.000)")
print("3:\tGreen Tea\t(Rp.28.000)")

order = float(input('Anda mau order nomor berapa? '))
if order <= 3 and order >0:
    q = int(input('Mau pesen berapa? '))
else:
    print('Pesanan tidak valid')
    
if order == 1:
    hasil = 30000*q
elif order == 2:
    hasil = 35000*q
elif order == 3:
    hasil = 28000*q

if hasil >= 50000:
    mem =input('Apakah anda punya member?').lower()
    if mem == 'yes':
        hasil = hasil-hasil*0.1
    elif mem == 'no':
        hasil = hasil
    else:
        print('jawaban lu ngawur')
print(f'Thank you for your order {name} for your order, your total is {hasil} ')