import random
import string

def encode(text):
    if len(text) < 1:
        return "Invalid input"

    # Step 1: move first letter to the end
    shifted = text[1:] + text[0]

    # Step 2: generate 3 random letters for start and end
    rand_start = ''.join(random.choices(string.ascii_lowercase, k=3))
    rand_end = ''.join(random.choices(string.ascii_lowercase, k=3))

    # Step 3: combine everything
    encoded = rand_start + shifted + rand_end
    return encoded


def decode(text):
    if len(text) <= 6:
        return "Invalid encoded string"

    # Step 1: remove 3 letters from start and end
    core = text[3:-3]

    # Step 2: move last letter to the beginning
    decoded = core[-1] + core[:-1]
    return decoded


# ===== Main Program =====
choice = input("Type 'e' to encode or 'd' to decode: ").lower()

if choice == 'e':
    user_text = input("Enter text to encode: ")
    print("Encoded string:", encode(user_text))

elif choice == 'd':
    user_text = input("Enter text to decode: ")
    print("Decoded string:", decode(user_text))

else:
    print("Invalid choice! Please type 'e' or 'd'")
