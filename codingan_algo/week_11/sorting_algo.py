a = [45,65,7,19,27]

def selectionsort(a):
    n = len(a)
    for i in range(n-1, 0, -1):
        imax = i
        for j in range(i):
            if a[j] >= a[imax]:
                imax = j
        a[imax], a[i] = a[i], a[imax]
    print(a)


def bubblesort(a):
    n = len(a)
    for i in range(0,n):
        for j in range(1,n-i):
            if a[j] < a[j-1]:
                a[j], a[j-1] = a[j-1], a[j]

    print(a)

def insertionsort(a):
    n = len(a)
    for i in range(1,n):
        next_val = a[i]
        j = i-1
        while j >= 0 and a[j] > next_val:
            a[j+1] = a[j]
            j -=1
            a[j+1] = next_val
    print(a)


insertionsort(a)


