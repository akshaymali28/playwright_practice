
file = open('test.txt')

print(file.read())
file.close()

print("************************************")

file1 = open('test.txt')

print(file1.read(2))
file1.close()

print("************************************")

file2 = open('test.txt')

print(file2.readline())
print(file2.readline())

file2.close()

print("************************************")

file3 = open('test.txt')

line = file3.readline()

while line != "":
    print(line)
    line = file3.readline()

file3.close()

print("************************************")

file4 = open('test.txt')

for line1 in file4.readlines():
    print(line1)

file4.close()

print("************************************")






