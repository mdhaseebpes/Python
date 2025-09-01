# a sample dictionary variable

a = {1: "first name", 2: "last name", "age": 33}

# print value having key=1
print(a[1])
# print value having key=2
print(a[2])
# print value having key="age"
print(a["age"])


marks = {
    "maths" : 79,
    "sciences" : 81,
     3 : "NAN",
     "history" : 82,
}

print(marks["maths"]) # 79
print(marks[3]) # NAN
print(marks) #{'maths': 79, 'sciences': 81, 3: 'NAN', 'history': 82}

# adding
marks["Biology"]  = 88
print(marks)  #{'maths': 79, 'sciences': 81, 3: 'NAN', 'history': 82, 'Biology': 88}

#empty dictionary
dict = {}
dict["firstName"] = "Haseeb"
dict["LastName"] = "Khan"
dict["age"] = 33
print(dict)  # {'firstName': 'Haseeb', 'LastName': 'Khan', 'age': 33}
