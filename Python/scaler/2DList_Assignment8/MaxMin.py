def main():
  arr = list(map(int , input().split()))

  N = arr[0]
  A = arr[1:]
  mx = max(A)
  mn = min(A)
  print(mx , mn )

if __name__ == '__main__':
    main()