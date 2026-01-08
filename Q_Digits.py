t = int(input())

while t:
    t -= 1

    x = input()
    li = list(x)

    n = len(li)

    while n != -0:
        print(li[n - 1], end=" ")
        n -= 1

    print("")
    li.clear()