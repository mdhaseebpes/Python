# tuple and list are same but tuple are immutable not modified once declared and uses () while declaring

days = ('mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun')

print(days)
print(type(days))
print(days[6])

#days[5] = 'jan' #TypeError: 'tuple' object does not support item assignment

# days.append('monday')  //AttributeError: 'tuple' object has no attribute 'append'
print(days)


a = (1, 2, 3, 4)
print(a)  # prints the whole tuple


b = ("hello", 1, 2, 3, "go")
print(b)  # prints the whole tuple

# index of tuples are also 0 based.


