A = [
    [1, 2, 3], # 0
    [4, 5, 6], # 1
    [7, 8, 9], # 2
    [0, 1, 2]  # 3
]
# number of rows
R = len(A)
# print(R)
C = len(A[0])
# print(C)

# Row wise
for r in range(R):
  for c in range(C):
    print(A[r][c])

# for row in A:
#   print(row)
print("*" * 10)
# Col wise
for c in range(C):
  for r in range(R):
    print(A[r][c])

print("*" * 10)
print(list(map(int, "4 5 6".split())))
