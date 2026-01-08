n = int(input())

li = list(map(int, input().split()))

li = [1 if x > 0 else 2 if x < 0 else x for x in li]

print(*li)