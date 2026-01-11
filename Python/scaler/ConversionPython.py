x=4
y =2.0
print(x+y)


a = 2.0
b = "2"
c = int(b)

print(a+c)
#print(b+c) TypeError: can only concatenate str (not "int") to str
#print(a+b)  TypeError: unsupported operand type(s) for +: 'float' and 'str'

marks = int(input())
if marks > 90 and marks <=100:
    print("A")
elif marks > 80 and marks <=90:
    print("B")
elif marks > 70 and marks <=80:
    print("C")
elif marks >=0 and marks <=70:
    print("D")

data = int(input("Enter the integer number: "))
print(data)
if data % 3 == 0 and data % 5 == 0:
    print("FizzBuzz")
elif data % 5 == 0:
    print("Buzz")
elif data % 3 == 0:
    print("Fizz")
else:
    print("Invalid data " + data)


gender = str(input("Enter your gender: "))
character = str(input("Enter the character: "))

if gender == "Male":
    if character == "good":
        print("Bheem")
    else:
        print("Kaliya")
else:
    print("Chutki")

