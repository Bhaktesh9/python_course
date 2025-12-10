file = open("Chapter8/mast.txt", "r")
data = file.read()
print(data)

with open("Chapter8/mast.txt", "r") as f:
    data = f.read()
    print(data)

