food=["Pizza", "Burger","Waffles","apple", "Mango"]
print(len(food))
print("First value:", food[0])

#Methods
marks = [90, 78, 88, 76, 95]
print(marks)
marks[0] = 99
print(marks)    

print(marks[1:3])
print(max(marks))
print(min(marks))

marks.append(100)
print(marks)
marks.sort()
print(marks)
marks.remove(100)
print(marks)
marks.pop(1)
print(marks)
marks.insert(1, 89)
print(marks)
