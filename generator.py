import string
import random

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    return password

# Main program
if __name__ == "__main__":
    print("🔐 Random Password Generator")
    length = int(input("Enter password length: "))
    password = generate_password(length)
    print("\nGenerated Password:", password)
