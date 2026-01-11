s = "Hello123World"
alphaCount = 0
numCount = 0

for char in s:
    if char.isalpha():
        alphaCount += 1
    elif char.isdigit():
        numCount += 1
    else:
        pass
print("alphabets : {} , numbers : {} ".format(alphaCount , numCount))
print(alphaCount + numCount)


def alphandig_count(s):
    '''Input: s takes the string as input
       Output: return count of alphabets and digits'''

    count_digit = 0
    count_alpha = 0

    # YOUR CODE GOES HERE

    return count_alpha, count_digit