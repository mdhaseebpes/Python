def returnSum(dict):
    sum = 0
    # dict.values() will have all the values of dictionary
    for i in dict.values():
          sum = sum + i
    print(sum)

returnSum({'x': 25, 'y': 25, 'z':50})


# a={'Aurn', 'Nikhil', 'Seeta'}
# a[0]= 'Arun'
# # print(a) # TypeError: 'set' object does not support item assignment

set1 = {1, 2, 4}
set2 = {4, 5, 6}
print(len(set1 + set2))