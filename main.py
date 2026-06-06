import random
import string

# Ask the user for the password length
length = int(input("Enter password length: "))

# Characters to use in the password
characters = string.ascii_lowercase + string.ascii_uppercase + string.digits

# Generate password
password_list = [random.choice(characters) for _ in range(length)]

# Shuffle the password
random.shuffle(password_list)

# Convert list to string
password = ''.join(password_list)

print("Generated Password:", password)