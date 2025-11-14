#1)
movies = []
movie1 = input("Enter the name of first movie: ")
movie2 = input("Enter the name of second movie: ")
movie3 = input("Enter the name of third movie: ")
movies.append(movie1)
movies.append(movie2)
movies.append(movie3)

print(movies)

#2)
marks = (87,64,33,95,76)
print("Highest marks:", max(marks))
print("Lowest marks:", min(marks))

#3) 
marks_input = int(input("Enter your marks: "))
if marks_input >= 90:
    print("Grade A")
elif marks_input >= 80:
    print("Grade B")
elif marks_input >= 70:
    print("Grade C")
else:
    print("Grade D")
