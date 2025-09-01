
obj = [2,3,4,5,6,7,8,9]
print(obj)

for item in obj:
    print(item)

print("--------------------")
# sum of first natural numbers 1+2+3+4+5
summation = 0
for i in range(1, 6):
    summation = summation + i
    print(summation)

print("-------Iterate by certain value-------------")
for j in range(1,10,2):
    print(j)

print("-------Skipping index and adding condition-------------")
for item in range(10):
    if item % 2 == 0:
        print(item)