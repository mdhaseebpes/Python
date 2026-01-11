def main():
    N = int(input())
    A = list(map(int, input().split()))
    X = int(input())

    index = X-1

    del A[index]

    for i in A:
        print(i,end=' ')

    return 0

if __name__ == '__main__':
    main()