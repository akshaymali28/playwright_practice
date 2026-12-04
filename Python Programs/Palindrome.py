
str = "madam"
rev = ""

for i in str:
    rev = i + rev

if str == rev:
    print(f"{str} is palindrome")
else:
    print(f"{str} is not palindrome")

print("************************************************")

s = input("Enter a string :")
reverse = ""

for j in s:
    reverse = j + reverse

if s == reverse:
    print(f"{s} is palindrome")
else:
    print(f"{s} is not palindrome")


