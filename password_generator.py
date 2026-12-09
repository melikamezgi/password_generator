import random
import string

length = int(input("Enter password length: "))

print("1. Letters")
print("2. Letters and numbers")
print("3. Letters, numbers and symbols")

level = input("Choose complexity: ")

if level == "1":
    characters = string.ascii_letters
elif level == "2":
    characters = string.ascii_letters + string.digits
elif level == "3":
    characters = string.ascii_letters + string.digits + string.punctuation
else:
    print("Invalid choice")
    exit()

password = ""

for i in range(length):
    password += random.choice(characters)

print("Generated password:", password)
