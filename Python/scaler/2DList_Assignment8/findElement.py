A = [1, 2, 3, 4, 5]

def find_index(a,x):
    for i in range(len(a)):
        if a[i] == x:
            return i
    return -1

print(find_index(A,5))
print(find_index(A,12))