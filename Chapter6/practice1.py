#write a python program to print numbers from 1 to 10 using a while looop
i = 1 
while i < 11:
    print(i)
    i += 1
# oppsite now

j = 10
while j > 0 :
    print(j)
    j -= 1

#Write a program to print even numbers from 1 50 
k = 1
while k <= 50:
    if k % 2 == 0:
        print(k)
    k += 1

#Write a program to print a pattern
n = 1
while n <= 4:
    print("*"*n )
    n +=1

#Write a program to print the multiplication table of anynumber
num = int(input("Enter a number: "))
i =1 
while i <=10:
    print(f"{num} x {i} = {num * i}")
    i += 1
    