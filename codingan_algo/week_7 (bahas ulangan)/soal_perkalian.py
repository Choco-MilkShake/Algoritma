def mul_from_to(first,last):
    hasil = 1
    if first > last:
        for i in range(last, first+1):
            hasil = hasil*i

    elif last>first:
        for i in range(first, last+1):
            hasil=hasil*i

    elif first == hasil:
        hasil = hasil * first

    return hasil

print(mul_from_to(8,5))
