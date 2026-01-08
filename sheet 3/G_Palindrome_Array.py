n = int(input())

li = list(map(int, input().split()))

li2 = li.copy()
li2.reverse()

if li == li2:
    print("YES")
else:
    print("NO")
