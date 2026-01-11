N = 3
for i in range(1, N+1):
    print('*' * i)

print()

def print_right_aligned_triangle(n):
  for i in range(1, n+1):
    spaces = " " * (n-i)
    stars = "*" * i
    print(spaces + stars)

print_right_aligned_triangle(5)

# Code for Pattern 3: Diamond Pattern
def print_diamond_pattern(n):
  # Upper half printing
  for i in range(1, n+1):
    spaces = " " * (n-i)
    stars = "*" * (2*i - 1)
    print(spaces + stars)

  # Lower half printing
  for i in range(n-1, 0, -1):
    spaces = " " * (n-i)
    stars = "*" * (2*i - 1)
    print(spaces + stars)

print_diamond_pattern(5)