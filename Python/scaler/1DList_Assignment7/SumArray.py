def calculate_sum(input_list):
    N = input_list[0]
    sum = 0
    for val in range(1,N+1):
        sum+= input_list[val]
    return sum


li = [5, 1, 2, 3 ,4, 5]
l2 = [4,10, 50 ,40 ,80]
print(calculate_sum(li))
print(calculate_sum(l2))

a = 23
t = (a)
print(type(t))

t = (10, 20, 30, 40)
print(t[1:-1])

print(ord('c'))

print(chr(70))

s = 'Scaler Academy'
print(s[0:5])

a = '1'
b = '2'
c = a + b
print(c)

a = 'abcd'
a += 'e'
print(len(a))