item = 8
while item >1:
    print(item)
    item = item -1

print("---------")
i = 1
while i < 10:
    if i % 2 == 0:
        print(i)
    i = i + 1

print("---------")
i = 1
while i < 10:
    if i  == 5:
        break
    i = i + 1
    print(i)

print("---------")
i = 10
while i > 1:
    if i == 9:
        i = i - 1
        continue
    if i == 3:
        break
    print(i)
    i = i - 1