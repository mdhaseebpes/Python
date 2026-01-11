
A = list(map(int, input().split()))
X = int(input())

idx = X - 1
A.pop(idx)

for num in A:
    print(num, end=" ")
