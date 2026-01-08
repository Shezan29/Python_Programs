t = int(input())

while t:
    t -= 1

    x, y = map(int, input().split())

    if x > y:
        x, y = y, x

    s = 0
    for i in range(x + 1, y):
        if i % 2 != 0:
            s += i

    print(s)