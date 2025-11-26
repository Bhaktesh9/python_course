def sqaure(num =10):
    return num * num
result = sqaure(7)
print("Square is:", result)
result = sqaure()
print("Square is:", result)


def func(user_input):
    vowels = "aeiouAEIOU"
    vowel_count = 0 
    const_count = 0   
    for i in user_input:
        if i in vowels:
            vowel_count += 1
        elif i.isalpha():
            const_count += 1
    return vowel_count, const_count
vowels, consts = func("Hello World")
print("Vowels:", vowels)
print("Consonants:", consts)
         