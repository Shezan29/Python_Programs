def primePrint(x):
    temp = int(x**0.5)

    for i in range(2, temp + 1):
        if x % i == 0:
            return
    else:
        print(x, end=" ")


n = int(input())

for i in range(2, n + 1):
    primePrint(i)