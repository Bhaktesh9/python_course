# Unordered collection of unique elements
languages = {"python","java","c++","python"}
print(languages)  # Output: {'c++', 'java', 'python'}
print(languages)
#accessing elements in a set
for lang in languages:
    print(lang)

#methods
languages.add("javascript")
print(languages)
languages.remove("java")
print(languages)
print("Is 'c++' in languages?", "c++" in languages)