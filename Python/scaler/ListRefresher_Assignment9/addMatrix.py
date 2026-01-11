def addMatrix(A, B):
    rows = len(A)
    cols = len(A[0])

    result = [[0] * cols for i in range(rows)]

    for i in range(rows):
        for j in range(cols):
            result[i][j] = A[i][j] + B[i][j]
    return result


print(addMatrix([[1, 1, 1],[2, 2, 2]], [[3, 3, 3],[4, 4, 4]]))

