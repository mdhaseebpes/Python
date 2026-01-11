# Your Code Goes Here
N = int(input())
A = list(map(int, input().split()))
X = int(input())
Y = int(input())

idx = X -1
idy = Y
A.insert(idx ,idy)

for num in A:
    print(num , end=" ")