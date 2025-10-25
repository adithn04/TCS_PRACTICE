a=[[1,2,3],
   [4,5,6],
   [7,8,9]]
for i in range(0,len(a)):
    for j in range(i+1,len(a)):
        temp = a[i][j]
        a[i][j] = a[j][i]
        a[j][i] = temp
print(a)