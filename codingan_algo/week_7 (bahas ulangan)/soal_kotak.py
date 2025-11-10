for i in range(1,8):
    if i == 1 or i == 7:
        a = 0
        while True:
            a+=1
            if a < 7:
                print('#', end='')
            elif a == 7:
                print('#')
                break
    elif i>1 and i<7:
        for x in range(1,4):
            if x == 1:
                print('#', end='')
            elif x == 2:
                print(' '*5, end='')
            elif x == 3:
                print('#')