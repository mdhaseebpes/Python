def get_index(tup, elem):
    ''' input:elem-indicates the element in the tuple,tup-indicates the tuple
         output:Return the index of the element.'''

    for val in range(len(tup)):
        if tup[val] == elem:
            return val
    return -1

print(get_index((10, 20, 30, 40, 50),30))

fruits = ("Orange")
print(type(fruits))