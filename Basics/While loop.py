
it = 4

while it > 1:
    print(it)
    it = it - 1

print ("While loop done")

print("*****************************************")

j = 5

while j > 1:
    if j != 3:
        print(j)

    j = j - 1
print("while loop over")

print("****************************************")

k = 5

while k > 1:
    if k == 3:
        break
    print(k)
    k = k - 1

print("while loop over")

print("****************************************")

m = 10

while m > 1:
    if m == 9:
        m = m - 1
        continue

    if m == 3:
        break

    print(m)
    m = m - 1

print("Done")



