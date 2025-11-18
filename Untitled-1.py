t = input("Введите текст= ")

w = ""
ws = []
for i in range(len(t)):
    if t[i]!=' ':
        w = w +t[i]
    else:
        if len(w) >0:
            ws.append(w)
            w= ''
if len(w) > 0:
    ws.append(w)




names =[]
nums =[]
for w in ws:
    find = False
    for i in range(len(names)):
        if names[i] == w:
            nums[i] = nums[i] + 1
            find = True
    if not find:
        names.append(w)
        nums.append(1)
for i in range(len(names)):
    print(names[i], nums[i])
