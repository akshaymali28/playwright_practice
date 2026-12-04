
s = "Python"
reverse = ""

for i in range (len(s) -1, -1, -1):
    reverse += s[i]

print(reverse)

print("************************************************")

ss = "World"
rev = ""
i = len(ss)-1

while i >= 0:
    rev += ss[i]
    i -= 1

print(rev)

print("************************************************")

a = input("Enter a string :")
empty = ""

for j in range(len(a) -1, -1, -1):
    empty += a[j]

print("Reversed string :", empty)

print("************************************************")

b = input("Enter a string :")
str1 = ""
k = len(b)-1

while k >= 0:
    str1 += b[k]
    k -= 1

print("Reversed string :", str1)






