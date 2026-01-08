n = int(input())

li = list(map(int, input().split()))

max = li[0]
for i in li:
    if i > max:
        max = i
print(max)
