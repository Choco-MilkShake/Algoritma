even_count = 0
odd_count = 0
negative_count = 0

while True:
    inter = int(input('masukkan angka dari -50 hingga 50 atau 0 utk keluar :' ))
    if inter == 0:
        break
    elif inter > 50 or inter < -50:
        print('out of range')
    elif inter <= 50 or inter >= -50:
        if inter %2 == 0:
            if inter < 0:
                print('its a negative number')
                negative_count += 1
            print('its an even number')
            even_count +=1
        elif inter %2 == 1:
            if inter < 0:
                print('its a negative number')
                negative_count +=1
            print('its an odd number')
            odd_count += 1
    print(f'total odd {odd_count}')
    print(f'total even {even_count}')
    print(f'total negative {negative_count}')

