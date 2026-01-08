s = input()

t = int(input())

li = list(map(int,input().split()))

for val in li:
    for i in range(val):
        print(s,end="")

    print("")