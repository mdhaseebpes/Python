def main():
    # DO NOT CHANGE THE CODE BELOW.
    global ii
    n = inp[ii: ii + 1][0]
    ii += 1
    mat = [[0 for i in range(n)] for j in range(n)]
    for i in range(n):
        for j in range(n):
            mat[i][j] = inp[ii: ii + 1][0]
            ii += 1
    # DO NOT CHANGE THE CODE ABOVE

    # YOUR CODE GOES BELOW HERE.
    # USE THE GIVEN MATRIX mat FOR ALL THE OPERATIONS.

    for i in range(n):
        if i % 2 == 0:
            # even row → left to right
            for j in range(n):
                print(mat[i][j], end=' ')
        else:
            # odd row → right to left
            for j in range(n - 1, -1, -1):
                print(mat[i][j], end=' ')

    return 0


if __name__ == '__main__':
    main()
