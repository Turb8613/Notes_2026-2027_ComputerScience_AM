with open ("Day1.txt","r") as numbers:
    data = numbers.read()
for each in data:
    if each == 860:
        print("Found 860")