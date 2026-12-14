uppercase = ""
lowercase = ""
numbers = ""
special = "!@#$%^&*()"

for code in range(65, 91):
    uppercase += chr(code)
for code in range(97, 123):
    lowercase += chr(code)
for code in range(48, 58):
    numbers += chr(code)

password = ""
seed = ""

for kind in "ABNS":
    prompt = "capital letters"
    characters = uppercase
    if kind == "B":
        prompt = "lowercase letters"
        characters = lowercase
    elif kind == "N":
        prompt = "numbers"
        characters = numbers
    elif kind == "S":
        prompt = "special characters"
        characters = special

    while True:
        try:
            count = int(input("How many " + prompt + "? Enter 0 for none: "))
            if count >= 0:
                break
            print("Enter 0 or a positive number.")
        except ValueError:
            print("Please enter a whole number.")

    seed += str(count)
    for index in range(count):
        position = abs(hash(kind + str(index))) % len(characters)
        password += characters[position]

if not password:
    print("The password must contain at least one character.")
else:
    shuffled = ""
    while password:
        position = abs(hash(seed + str(len(shuffled)))) % len(password)
        shuffled += password[position]
        password = password[:position] + password[position + 1:]
    print("Password:", shuffled)
