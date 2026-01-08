n = int(input())

li = list(map(int, input().split()))

minimum = min(li)

pos = li.index(minimum)

print(minimum, pos + 1)
