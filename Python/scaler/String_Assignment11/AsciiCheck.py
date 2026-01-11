def solve(A, B):
    target = chr(B)  # Convert ASCII to character

    for i in range(len(A)):  # Loop through string
        if A[i] == target:
            return i  # Return leftmost index

    return -1

print(solve("aabbcc",98))