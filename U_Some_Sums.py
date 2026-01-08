n, a, b = map(int, input().split())

s = 0
for i in range(1, n + 1):
    temp = i

    sum_of_digits = 0
    while temp != 0:
        digit = temp % 10
        temp //= 10
        sum_of_digits += digit

    if sum_of_digits >= a and sum_of_digits <= b:
        s += i

print(s)