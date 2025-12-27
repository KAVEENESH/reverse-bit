a = int(input("Enter decimal number: "))
b = ""
g = a
while g > 0:
    b = str(g % 2) + b
    g //= 2
print("Binary before:", b)
h = ""
for i in b:
    if i == '0':
        h += '1'
    else:
        h += '0'
print("Binary after :", h)
j = 0
k = len(h) - 1
for i in h:
    j += int(i) * (2 ** k)
    k -= 1
print("Decimal:", j)