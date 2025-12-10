file = open("Chapter8/certificate.txt", "r")
dataoffile = file.read()
dataoffile = dataoffile.lower()
if "live" in dataoffile:
    print("The certificate has live") 
else:
    print("The certificate does not have live")