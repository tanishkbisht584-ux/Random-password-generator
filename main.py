import random
import string

def generate_password():
    length = int(input("Enter the length of password: "))
    include_uppercase = input("Include uppercase Letters? (yes/no): ").strip().lower() == 'y'
    include_special = input("Include Special Characters? (yes/no): ").strip().lower() == 'y'
    include_digits = input("Include Digits? (yes/no): ").strip().lower() 
    if length < 4:
        print("Password length should be at least 4 characters.")
        return
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase if include_uppercase == "yes" else ""
    special = string.punctuation if include_special == "yes" else ""
    digits = string.digits if include_digits == "yes" else ""
    all_characters = lower + upper + special + digits


    required_characters = []
    if include_uppercase == "yes":
        required_characters.append(random.choice(upper))
    if include_special == "yes":
        required_characters.append(random.choice(special))
    if include_digits =="yes":
        required_characters.append(random.choice(digits))


    remaning_length = length - len(required_characters)
    password = required_characters
    for _ in range(remaning_length):
        character = random.choice(all_characters)
        password.append(character)
    random.shuffle(password)
    str_password = ''.join(password)
    return str_password

password = generate_password()
print("Generated Password:", password)
