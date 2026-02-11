import random
import string

length = int(input("Length (12): ") or "12")
print("Uppercase (Y/n): ", end="")
uppercase = input().lower() != 'n'
print("Lowercase (Y/n): ", end="")
lowercase = input().lower() != 'n'
print("Numbers (Y/n): ", end="")
numbers = input().lower() != 'n'
print("Symbols (y/N): ", end="")
symbols = input().lower() == 'y'

chars = ""
if uppercase: chars += string.ascii_uppercase
if lowercase: chars += string.ascii_lowercase
if numbers: chars += string.digits
if symbols: chars += "!@#$%^&*"

password = [random.choice(chars) for _ in range(length)]
random.shuffle(password)
print(f"\n🔐 Password: {''.join(password)}")