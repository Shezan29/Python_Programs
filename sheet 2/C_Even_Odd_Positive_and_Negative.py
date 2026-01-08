n = int(input())

ev = 0
odd = 0
pos = 0
neg = 0

arr = list(map(int, input().split()))

for i in range(n):
    if arr[i] % 2 == 0:
        ev += 1
    else:
        odd += 1

    if arr[i] > 0:
        pos += 1
    elif arr[i] < 0:
        neg += 1

print("Even:", ev)
print("Odd:", odd)
print("Positive:", pos)
print("Negative:", neg)
