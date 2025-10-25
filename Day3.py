# a="11"
# b="1"
# dec_A, dec_B =0,0

# for i in range(len(a)):
#   new = int(a[-i])
#   dec_A = dec_A+new*(2**i)

# for i in range(len(b)):
#   new = int(b[-i])
#   dec_B = dec_B+new*(2**i)

# c = dec_A+dec_B

# num=""
# while c>0:
#   num=str(c%2)+num
#   c=c//2
  
# print(num)


# print(c)  
# print(dec_A)
# print(dec_B)

"""
a="java program"
b=a.split()
for i in b:
    print(i[::-1],end=" ")
"""

# a="hello java"
# b=a[::-1]
# print(b)

# a="logic"
# b=['a','e','i','o','u']
# d=['b','f','j','p','v']
# c=""
# for i in a:
#     if i in b:
#         c+=d[b.index(i)]
#     else:
#         c+=i
# print(c)

# a="logic"
# B=""
# for i in a:
#     if i in "aeiou":
#         B+=chr(ord(i)+1)
#     else:
#         B+=i
# print(B)

s = "egg"
for i in s:
    print(chr(ord(i)+1),end="")


