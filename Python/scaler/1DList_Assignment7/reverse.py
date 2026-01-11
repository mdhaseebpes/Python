arr = list(map(int, input().split()))

N = arr[0]
A = arr[1:]

for num in reversed(A):
    print(num,end= " ")