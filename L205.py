s = "egg"
t = "adda"

c = ""
d = ""
a = True

for i in range(len(s)):

    if s[i] in c:
        pos = c.index(s[i])
        if t[i] != d[pos]:
            a = False
            break
    else:
        if t[i] in d:
            a = False
            break
        c += s[i]
        d += t[i]
print(c)

if a:
    print("Isomorphic")
else:
    print("Not isomorphic")

