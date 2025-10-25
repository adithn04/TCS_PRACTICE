a = [1, 2, 0, 7, 5, 0, 9]
j=0
for i in range(len(a)):
    if a[i] !=0:
        a[i], a[j] = a[j], a[i]
        j += 1
print(a)