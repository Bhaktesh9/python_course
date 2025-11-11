# Section A 
#1) What are data types in python?List any 4 with examples
#are the classification of data items
# Integer - 56
#String- Bhakteshp
#float - 5.6
#Boolean-true
# 2) Difference between implicit and explicit conversion
# Implicit conversion is when python automatically converts data type while explicit is when user manually converts data type
#3) What are operators? Explain any 3 types with example
# Operators are symbols that perform tasks on varialbles
#arithmetic operators- this operator performs mathematical operations eg +, - ,* / etc
#comparison operators- this operator compares two values eg ==, !=, > , < etc
#logical operators- this operator combines conditional statements eg and , or , not

#Section B
#Question:Take input in celcius and print its equivalent in farehnheit and kelvin
Celcius = float(input("Enter temperature in celcius: "))
Farenheit = (Celcius * 9/5) + 32
kelvin = Celcius + 273.15
print("Output:")
print("Farenheit:", Farenheit)
print("Kelvin:", kelvin)

#Question 2: Write a program that takes total bill amount and number of friends as input.
#calculate how much each person will pay
totalBill= float(input("Total bill: "))
friends = int(input("Friends: "))
amountPerPerson = totalBill / friends   
print("Each will pay:", amountPerPerson)
print(type(amountPerPerson))