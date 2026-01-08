a, b = map(int, input().split())

if a > b:
    L = a
    S = b
else:
    L = b
    S = a

while True:
    R = L % S

    if R == 0:
        break

    L = S
    S = R


print(S)
