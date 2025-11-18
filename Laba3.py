p = int(input("Введите количество элементов списка= "))
a = []
for i in range(p):
    a.append(int(input()))

f = -1
l = -1

for i in range(len(a)):
    if a[i] < 0:
        if f == -1:
            f = i
        l = i

s = 0
if f != -1 and l > f:
    for i in range(f + 1, l):
        s= s + a[i]
print("Сумма =", s)
b = []

for i in range(len(a)):
    if a[i] > 4 or a[i]< -4:
        b.append(a[i])

while len(b) < p:
    b.append(0)
for i in range(len(b)):
    print(b[i], end=" ")
