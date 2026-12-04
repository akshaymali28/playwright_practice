
num = int(input("Enter number :"))
fact = 1

for i in range(1, num+1):
    fact *= i

print(f"Factorial of {num} : {fact}")

print("************************************************")

num = int(input("Enter number : "))
fact = 1
j = 1

while j <= num:
    fact *= j
    j += 1

print(f"Factorial of {num} :", fact)


