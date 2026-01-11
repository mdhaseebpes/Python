students = ["A" , "B" , "C"]

for i in range(len(students)):
    print(students[i])


names = ["A" , "B" , "C"]
if "B" in names:
    for i in range(len(names)-1, -1, -1):
        print(names[i], end=" ")


for i in range(len(students)):
        print(i, students[i])

for i, name in enumerate(students):
        print(i, name)
