import random
import string

def generate_password(length=12, use_digits=True, use_uppercase=True, use_symbols=True):
    # Base character set
    characters = string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_symbols:
        characters += string.punctuation

    # Check if character set is not empty
    if not characters:
        raise ValueError("No characters available for password generation!")

    # Generate password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# User input
if __name__ == "__main__":
    print("Random Password Generator")
    length = int(input("Enter password length: "))
    use_digits = input("Include digits? (y/n): ").lower() == 'y'
    use_uppercase = input("Include uppercase letters? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    password = generate_password(length, use_digits, use_uppercase, use_symbols)
    print("\nGenerated Password:", password)
