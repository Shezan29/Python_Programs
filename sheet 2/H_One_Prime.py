x = int(input())
temp = int(x**0.5)

for i in range(2, temp + 1):
    if x % i == 0:
        print("NO")
        break
else:
    print("YES")
