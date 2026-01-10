n = int(input())
li = list(map(int, input().split()))
data = {}
for i in range(n):
    if li[i] <= 10:
        data[i] = li[i]
        
for key, val in data.items():
    print(f"A[{key}] = {val}")