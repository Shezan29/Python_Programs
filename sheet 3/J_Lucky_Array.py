n = int(input())

li = list(map(int, input().split()))

minimum = min(li)

cnt = li.count(minimum)

if cnt % 2 == 0:
    print("Unlucky")
else:
    print("Lucky")