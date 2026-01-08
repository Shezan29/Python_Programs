n = input()

li = list(n)
revLi = li.copy()
revLi.reverse()

x = ""
for item in revLi:
    x += item
x = int(x)

print(x)

if li == revLi:
    print("YES")
else:
    print("NO")
