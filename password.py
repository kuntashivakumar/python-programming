import random
import string

def generate_password(length):
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation
    all_chars = letters + digits + symbols

    # Ensure password has at least one of each type
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest of the password
    password += random.choices(all_chars, k=length - 3)
    random.shuffle(password)

    return ''.join(password)
# Ask user for desired length
try:
    user_length = int(input("Enter desired password length: "))
    if user_length < 3:
        print("Password length must be at least 3 characters.")
    else:
        print("Generated password:", generate_password(user_length))
except ValueError:
    print("Please enter a valid number.")