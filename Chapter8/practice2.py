#Print how many lines are there in the file certificate.txt
try:
    with open("Chapter8/certificate.txt", "r") as f:
        lines = len(f.readlines())
        print(lines)
except FileNotFoundError:
    print("The file certificate.txt does not exist.")