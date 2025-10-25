# a=[1,2,0,7,5,0,9]
# j=0

# b=[]
# c=[]
# for i in range(0,len(a)):
#     if a[i]==0:
#         b.append(a[i])
#     else:
#         c.append(a[i])
# print(c+b)

# for i in range(len(a)):
#     if a[i] != 0:
#         a[i], a[j] = a[j], a[i]
#         j += 1
# print(a)

# a="a1b22c3d4e5f6"
# b=[]
# c = []
# vow = {'a','e','i','o','u','A','E','I','O','U'}
# new = []
# rem = []
# j=1

# for i in a:
#     b.append(i)
#     if '0' <= i <= '9':
#         c.append(i)
#     elif i in vow:
#         new.append(i)
#     elif i not in vow:
#         rem.append(i)
# print(b)

# res = c + new + rem
# print(res)

# a = [1,9,8,5,6,3,2]
# a.sort()
# print(a)

# a=[3,5,2,8,6,4,7,1]

# for i in range(len(a) - 1):
#     for j in range(len(a) - 1 - i):
#         if a[j] > a[j +1]:
#             a[j], a[j+ 1] = a[j + 1], a[j]
# print(a)

# a="silent"
# b="listen"
# c=[]
# d=[]
# for i in a:
#     c.append(i)

# for i in b:
#     d.append(i)

# for i in range(len(c)):
#     if c[i] in d:
#         d.remove(c[i])

# if len(d)==0:
#     print("anagram")
# else:
#     print("not anagram")

#sorted array split
# a = [1, 2, 0, 7, 5, 0, 9]
# j=0
# b=[]
# for i in range(len(a)):
#     for j in range(len(a)-1-i):
#         if a[j] >= a[j+1]:
#             a[j], a[j+1] = a[j+1], a[j]
# print(a)
# mid=len(a)//2
# d=a[:mid]
# e=a[mid:]
# print(d)
# for i in range(len(e)):
#     for j in range(len(e)-1-i):
#         if e[j] <= e[j+1]:
#             e[j], e[j+1] = e[j+1], e[j]
# print(e)
# print(d+e)

a = [1, 2, 0, 7, 5, 0, 9]
j=0
mid=len(a)//2
d=a[:mid]

for i in range(len(d)):
    for j in range(len(d)-1-i):
        if d[j] >= d[j+1]:
            d[j], d[j+1] = d[j+1], d[j]
print(d)

e=a[mid:]
for i in range(len(e)):
    for j in range(len(e)-1-i):
        if e[j] <= e[j+1]:
            e[j], e[j+1] = e[j+1], e[j]
print(e)
print(d+e)

