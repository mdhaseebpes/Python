# n= int(input())
# div = 0
# for val in range(2, n):
#     if n % val == 0:
#         div += 1
# if div == 0:
#     print("Prime number")
# else:
#     print("Not a prime number")


# a = int(input())
# while a > 1:
#     last = a % 10
#     print(last)
#     a//=10

# a = int(input())
# reverse=0
# while a > 1:
#     last = a % 10
#     reverse = reverse*10 + last
#     a = a // 10
# print(reverse)

a = 5
for _ in range(5):
    for n in range(1, a+1):
        print("*", end=" ")
    print()

