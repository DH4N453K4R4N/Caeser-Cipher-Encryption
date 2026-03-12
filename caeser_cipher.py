# Interactive Caesar Cipher in Python

def encrypt(text, shift):
    """Encrypts the text using Caesar Cipher with the given shift"""
    result = ""
    for char in text:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            result += chr((ord(char) - offset + shift) % 26 + offset)
        else:
            result += char
    return result

def decrypt(text, shift):
    """Decrypts the text using Caesar Cipher with the given shift"""
    return encrypt(text, -shift)

# Main program
print("=== Caesar Cipher ===")
choice = input("Do you want to Encrypt (E) or Decrypt (D)? ").strip().upper()

if choice not in ["E", "D"]:
    print("Invalid choice. Please enter E for Encrypt or D for Decrypt.")
else:
    message = input("Enter your message: ")
    shift = int(input("Enter the shift (number of letters to shift): "))

    if choice == "E":
        processed = encrypt(message, shift)
        print(f"Encrypted message: {processed}")
    else:
        processed = decrypt(message, shift)
        print(f"Decrypted message: {processed}")
