n = int(input())

li = list(map(int, input().split()))

for i in range(n):
    idx = i
    for j in range(i, n):
        if li[j] < li[idx]:
            idx = j
    li[i], li[idx] = li[idx], li[i]

print(*li)