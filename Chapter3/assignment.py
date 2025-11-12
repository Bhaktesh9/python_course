#1) Write  a program that takes a sentence and prints
# Total chars
#Uppercase verison adn lower case
sentence=input("Enter a sentence: ")

print("Output: ")
total_chars = len(sentence)
print("Totalchars: ",total_chars)
upepercase= sentence.upper()
print("Uppercase: ",upepercase)
lowercase= sentence.lower()
print("Lowercase: ",lowercase)

#2) Program that takes a word or sentence as input and prints:
#First letter, last and the total length
word= input("Enter a word: ")
first_char = word[0]
last_char = word[-1]
length_of_word = len(word)
print("First character:", first_char)
print("Last character:", last_char)
print("Length of word:", length_of_word)    