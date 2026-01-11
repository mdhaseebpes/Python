a = 'scaler123'
print(a.endswith('ler'))

a = {'a': 'A'}
print(type(a))

a = {'Scaler': 1}
a.pop('Scaler')
print(len(a))

a = {}
print(type(a))

l = [1, 1, 2, 2, 3, 3]
s = set(l)
print(len(s))

for i in range(-6, -10, -1):
     print(i, end =" ")


numbers = [10, 20, 30, 40, 50]
total = 0
for i in numbers:     #blank, Here we want to go through each element of the numbers, i refers to those elements
  total = total + i

num_size = len(numbers)
avg = total/num_size
print(avg)