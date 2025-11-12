#Question1: Program that take users name as input adn prints
# first char last char and total length of the name

Name = input("Enter your name: ")
first_char = Name[0]
last_char = Name[-1]
length_of_name = len(Name)
print("First character:", first_char)
print("Last character:", last_char)
print("Length of name:", length_of_name)    