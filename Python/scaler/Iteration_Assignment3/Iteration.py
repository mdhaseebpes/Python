n=8
while n>=0:
    n -= 2
    if n%2==0:
        continue
    print(n, end=" ")
else:
    print("Exec", end=" ")


print()
a = int(input())
for val in range(1, a + 1):
    print(val, end=' ')


