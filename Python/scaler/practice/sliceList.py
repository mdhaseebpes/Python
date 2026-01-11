
A = [ 9, 7, 10, 12 ,18]
print(len(A))
#startIncluded  , end(excluded)
print(A[1:4])


students = ["Kusum", "Shubham", "Pooja"]
print("Kusum" in students)  # Output: True
print("Aakar" in students)  # Output: False

nums = [0, 1, 2, 3, 4, 5]
print(len(nums))
print(nums[1:4])    # Output: [1, 2, 3]
print(nums[:3])     # Output: [0, 1, 2] (from start up to index 3)
print(nums[3:])     # Output: [3, 4, 5] (from index 3 to the end)

#slice - A[start:end:step]
nums = [0, 1, 2, 3, 4, 5]
print(nums[::2])    # Output: [0, 2, 4] (Every second element from the beginning)
print(nums[::-1])   # Output: [5, 4, 3, 2, 1] (Reverses the list)
print(nums[::-2])   # Output: [5, 3, 1] (Every second element, starting from the end and moving backward)
