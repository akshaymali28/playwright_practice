
values = [1, 2, 3, "Akshay", 5]
print(values)
print(type(values))

print(values[0])
print(values[2])

print(values[-1])

print(values[:2])
print(values[1:4])
print(values[:4])
print(values[:-1])

values.insert(4, "Mali")
print(values)

values.append("new")
print(values)

values[3] = "AKSHAY"
print(values)

del values[6]
print(values)

values.remove(3)
print(values)

