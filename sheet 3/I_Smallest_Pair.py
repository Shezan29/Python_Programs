t = int(input())

while t:
    t -= 1
    n = int(input())

    arr = list(map(int, input().split()))

    li = []
    for i in range(n):
        for j in range(i + 1, n):
            x = arr[i] + arr[j] + j - i
            li.append(x)

    print(min(li))