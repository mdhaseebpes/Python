# x = int(input())
# y = int(input())
#
# q = 0
# r = 0
#
# # Block A
# while x > y:
#     x -= y
#     q += 1
# print(q, r)
#
# # Block B
# while x >= y:
#     x -= y
#     q += 1
# print(q, y)
#
# # Block C
# while x >= y:
#     x -= y
#     q += 1
# print(q, x)

def main():
    n = int(input())
    sum = 0
    while n >=1:
        digit = n % 10
        sum+= digit
        n = n//10
    print(sum)



if __name__ == '__main__':
    main()