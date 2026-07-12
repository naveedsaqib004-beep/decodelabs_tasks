import random
import string

def generate_password(length):
    # Characters jinse password banega: letters + numbers + symbols
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Random tareeqe se 'length' characters choose karna
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Main program
print("=== Random Password Generator ===")
length = int(input("Password ki length batayein (e.g., 8): "))

password = generate_password(length)
print(f"Aapka generated password hai: {password}")
