A = [10,2,9,4,5,1,2,3]
A.sort()
print(A)
A.sort(reverse=True)
print(A)
C = A   # Both C and A will point to same list
B = A.copy() # copies the current state of list in B
A.clear()
print(A)
print(C)  # As Both C and A was pointing to same list on clearing A list data even C becomes empty
print(B)

######################################

D = [4, 3, 2, 1, 9, 22, 213, 10]
D.append('3')
print(D) # will append any data type = string , boolean ....[4, 3, 2, 1, 9, 22, 213, 10, '3']
D.pop()
print(D)  #[4, 3, 2, 1, 9, 22, 213, 10]


"""## Some Methods in a List"""

li = [1, 2, 3]
li.extend([4, 5, 6])
    # li is now [1, 2, 3, 4, 5, 6]
    #li.extend(4) #would cause an error as 4 is not an iterable

li = [1, 2, 3, 4]
li.insert(1, "Aakar")
    # li is now [1, 'Aakar', 2, 3, 4]

li = [1, 2, 3]
x = li.pop()
    # x is now 3, li is now [1, 2]
y = li.pop(0)
    # y is now 1, li is now [2]

li = [1, 2, 2, 3]
li.remove(2)
    # li is now [1, 2, 3]

li = [1, 2, 2, 3]
print(li.count(2)) # Output: 2

li = [1, 2, 2, 3]
print(li.index(3)) # Output: 3
    # print(li.index(5)) # Would raise ValueError

li = [1, 2, 3]
print(len(li)) # Output: 3

nums = [3, 1, 2]
nums.sort()
    # nums is now [1, 2, 3]
nums.sort(reverse=True)
    # nums is now [3, 2, 1]

nums = [1, 2, 3]
nums.reverse()
    # nums is now [3, 2, 1]

nums = [1, 2, 3, 4]
b = nums.copy()
print(b)    # Output: [1, 2, 3, 4]
nums.append(5)
print(nums) # Output: [1, 2, 3, 4, 5]
print(b)    # Output: [1, 2, 3, 4] (b is unchanged)

nums = [1, 2, 3]
nums.clear()
    # nums is now []

a = [1, 2, 3]
b = [4, 5, 6]
c = a + b
print(c) # Output: [1, 2, 3, 4, 5, 6]
print(a) # Output: [1, 2, 3] (original list 'a' is unchanged)
print(b) # Output: [4, 5, 6] (original list 'b' is unchanged)