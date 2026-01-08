while True:
    a,b = map(int, input().split())
    if a <= 0 or b <= 0:
        break

    if b < a:
        start = b
        end = a
    else:
        start = a
        end = b

    li = []

    for i in range(start,end+1):
        li.append(i)

    print(*li,sep=" ",end=" ")
    print(f"sum ={sum(li)}")