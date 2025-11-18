s = input("Введите строку= ")
res =""
k = 0 

for i in range(len(s)):
    c = s[i]
    if c =="(":
        k = k+1
        res = res + c
    elif c ==")":
        if k > 0:
            k = k-1
        res = res + c
    else:
        if k == 0:
            res = res + c
print(res)
