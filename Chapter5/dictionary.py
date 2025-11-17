# Dictonary are unordered, changeable and donot have duplicate values.

student ={
    "name":"Bhaktesh patel",
    "age":21,
    "city":"Nakuru",
    "rollNumber": 673583,
    "name":"SANJU" #duplicate value will be ignored and the last value will be taken
}
print(type(student))
print(student["name"])
print(student)
print(student["city"])

student["city"] ="New York"
print(student)

student["Courses"] = "maths"
print(student)

student.pop("Courses")
print(student)

print(student.keys())
print(student.values())
print(student.items())