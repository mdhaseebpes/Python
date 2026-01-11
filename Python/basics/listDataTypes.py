# list of having only integers
a = [1, 2, 3, 4, 5, 6]
print(a)

# list of having only strings
b = ["hello", "john", "reese"]
print(b)

# list of having both integers and strings
c = ["hey", "you", 1, 2, 3, "go"]
print(c)

# index are 0 based. this will print a single character
print(c[1])  # this will print "you" in list c

c.append("finish") # adding at the end
print(c)

print(c[1:4]) #['you', 1, 2]

del c[6] # delete ['hey', 'you', 1, 2, 3, 'go']
print(c)



