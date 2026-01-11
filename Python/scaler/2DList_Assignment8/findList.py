A = [ 1,2,3,4,5]
for val in range(len(A)):
    if A[val] == 3:
        print("true")
    elif A[val] == 10:
        print("false")


odds = [i for i in range(1,11) if i % 2 != 0]
print(odds)

li = [(i, j) for i in range(3) for j in range(3) if i != j]
print(li)