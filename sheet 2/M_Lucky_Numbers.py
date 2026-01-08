a, b = map(int, input().split())

unlucky = [0, 1, 2, 3, 5, 6, 8, 9]
count = 0

for i in range(a, b + 1):
    flag = True
    temp = i
    while temp != 0:
        last_digit = temp % 10
        temp //= 10

        if last_digit != 4 and last_digit != 7:
            flag = False
            break

    if flag == True:
        print(i, end=" ")
        count += 1

if count == 0:
    print(-1)