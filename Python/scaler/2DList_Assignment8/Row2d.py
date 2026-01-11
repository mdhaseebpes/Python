def main():
    # Read N and M
    N, M = map(int, input().split())

    # Process each row
    for _ in range(N):
        row = list(map(int, input().split()))

        # Print the row with a space at the end
        for val in row:
            print(val, end=' ')
        print()  # Move to the next line

    return 0


if __name__ == '__main__':
    main()
