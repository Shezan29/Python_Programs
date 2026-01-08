n = 12345
temp = n
s=0
while temp!=0:
    d = temp%10
    temp/=10
    s = s+d

print(s)    