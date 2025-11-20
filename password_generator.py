import random
import string

length = int(input("Enter password length: "))

use_digits = input("Include numbers? (y/n): ").lower()
use_symbols = input("Include symbols? (y/n): ").lower()

chars = string.ascii_letters

if use_digits == "y":
    chars += string.digits
if use_symbols == "y":
    chars += string.punctuation

if len(chars) == 0:
    chars = string.ascii_letters

password = ""
for _ in range(length):
    password += random.choice(chars)

print("Generated Password:", password)
