print("Starting with Python..")

#Varaibles
a=3
b=5
c=a+b
print(c)

d , e , f = 44 , 55 , "Add"
#print(d + f ) //TypeError: unsupported operand type(s) for +: 'int' and 'str'

print("{} {} {}" .format("Value after" ,f ,d+e))

print(type(c))
print(type(d))
print(type(f))