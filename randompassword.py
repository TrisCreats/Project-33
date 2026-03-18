import random
import string
def generate_password(length=12):
    if length < 3:
        raise ValueError("Password length should be at least 3")
    lower = random.choice(string.ascii_lowercase)
    upper = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)

    remaining_length = length - 3
    all_chars = string.ascii_letters + string.digits
    remaining_chars = random.choices(all_chars, k=remaining_length)

    password_list = [lower, upper, digit] + remaining_chars

    random.shuffle(password_list)
    password = ''.join(password_list)
    return password
print("Generated Password:", generate_password(12))