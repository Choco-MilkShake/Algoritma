def sem():
    semester = 0
    while True:
        semester=int(input('Anda semester berapa sekarang? '))
        if semester > 0 and semester <=14:
            print(f'Baiklah anda sekarang semester : {semester}')
            return semester
        else:
            print('invalid tolong coba lagi')
        
def gpa():
    total_nilai=0
    for i in range (1, semester+1):
         while True:
            nilai = float(input(f'masukkan IPK anda di semester {i} :'))
            if 0 <= nilai <=4:
                total_nilai += nilai
                break
            else:
                print('nilai tidak valid silahkan coba kembali')
    return total_nilai

def hasil():
    rata2 = round(total_nilai/semester, 2)
    print(f'IPK rata-rata anda adalah {rata2}!')
    return rata2

def rating():
    if rata2 >= 3.7:
        print('Grade A')
    elif rata2 >= 3.3:
        print('Grade -A')
    elif rata2 >= 3:
        print('Grade B+')
    elif rata2 >= 2.7:
        print('Grade B')
    elif rata2 >= 2.3:
        print('Grade B-')
    elif rata2 >= 2:
        print("Grade C")
    else:
        print('No Grade')
    
def lulus():
    if 2.0 <= rata2 <= 4.0:
        print('Selamat anda memenuhi IPK minimum, pertahankan lagi!')
    else:
        print('IPK anda tidak memenuhi standar, tingkatkan lagi! ')
    
semester = sem()
total_nilai = gpa()
rata2 = hasil()
rating()
lulus()