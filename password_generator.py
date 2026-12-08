# Password Generator - by Jonathan
import random
import string

print("Welcome to Jonathan's Password Generator")

length = int(input("How long should your password be? "))

letters = string.ascii_letters
digits = string.digits
symbols = "!@#$%^&*"

all_chars = letters + digits + symbols

password = ""
for i in range(length):
    password += random.choice(all_chars)

print(f"\nYour strong password is: {password}")
print("Don't share it with anyone!")
