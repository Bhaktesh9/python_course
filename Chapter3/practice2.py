#program that takes ur fav color name as inputs and prints:
# the middle 3 charc    
#the last 2

color= input("Enter your favorite color: ")
middle = len(color)//2
middle_chars = color[middle-1:middle+2]
last = color[-2:]
print("Middle 3 characters:", middle_chars)
print("Last 2gree characters:", last)