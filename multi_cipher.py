# Multi-Algorithm Encryption/Decryption Program

import string

# --- Caesar Cipher ---
def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            result += chr((ord(char) - offset + shift) % 26 + offset)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

# --- Reverse Cipher ---
def reverse_encrypt(text):
    return text[::-1]

def reverse_decrypt(text):
    return text[::-1]

# --- Atbash Cipher ---
def atbash_encrypt(text):
    result = ""
    for char in text:
        if char.isupper():
            result += chr(90 - (ord(char) - 65))
        elif char.islower():
            result += chr(122 - (ord(char) - 97))
        else:
            result += char
    return result

def atbash_decrypt(text):
    return atbash_encrypt(text)

# --- XOR Cipher ---
def xor_encrypt(text, key):
    return ''.join([chr(ord(c) ^ key) for c in text])

def xor_decrypt(text, key):
    return xor_encrypt(text, key)

# --- ROT13 Cipher ---
def rot13(text):
    return caesar_encrypt(text, 13)

# --- Vigenère Cipher ---
def vigenere_encrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0
    for char in text:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            k = ord(key[key_index % len(key)]) - 65
            result += chr((ord(char) - offset + k) % 26 + offset)
            key_index += 1
        else:
            result += char
    return result

def vigenere_decrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0
    for char in text:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            k = ord(key[key_index % len(key)]) - 65
            result += chr((ord(char) - offset - k) % 26 + offset)
            key_index += 1
        else:
            result += char
    return result

# --- Simple Substitution Cipher ---
def substitution_encrypt(text, mapping):
    result = ""
    for char in text:
        if char.isupper():
            result += mapping.get(char, char)
        elif char.islower():
            result += mapping.get(char.upper(), char).lower()
        else:
            result += char
    return result

def substitution_decrypt(text, reverse_mapping):
    result = ""
    for char in text:
        if char.isupper():
            result += reverse_mapping.get(char, char)
        elif char.islower():
            result += reverse_mapping.get(char.upper(), char).lower()
        else:
            result += char
    return result

# --- Main Program ---
def main():
    print("=== Multi-Algorithm Encryption/Decryption ===")
    print("Choose an algorithm:")
    print("1. Caesar Cipher")
    print("2. Reverse Cipher")
    print("3. Atbash Cipher")
    print("4. XOR Cipher")
    print("5. ROT13 Cipher")
    print("6. Vigenère Cipher")
    print("7. Simple Substitution Cipher")
    
    choice = input("Enter choice (1-7): ").strip()
    if choice not in [str(i) for i in range(1,8)]:
        print("Invalid choice!")
        return

    operation = input("Do you want to Encrypt (E) or Decrypt (D)? ").strip().upper()
    if operation not in ["E","D"]:
        print("Invalid operation!")
        return

    message = input("Enter your message: ")

    if choice == "1":
        shift = int(input("Enter the shift (number of letters): "))
        if operation == "E":
            print("Encrypted:", caesar_encrypt(message, shift))
        else:
            print("Decrypted:", caesar_decrypt(message, shift))
    elif choice == "2":
        if operation == "E":
            print("Encrypted:", reverse_encrypt(message))
        else:
            print("Decrypted:", reverse_decrypt(message))
    elif choice == "3":
        if operation == "E":
            print("Encrypted:", atbash_encrypt(message))
        else:
            print("Decrypted:", atbash_decrypt(message))
    elif choice == "4":
        key = int(input("Enter a numeric key (0-255): "))
        if operation == "E":
            print("Encrypted:", xor_encrypt(message, key))
        else:
            print("Decrypted:", xor_decrypt(message, key))
    elif choice == "5":
        print("Encrypted/Decrypted:", rot13(message))  # same function
    elif choice == "6":
        key = input("Enter a keyword (letters only): ")
        if operation == "E":
            print("Encrypted:", vigenere_encrypt(message, key))
        else:
            print("Decrypted:", vigenere_decrypt(message, key))
    elif choice == "7":
        # Example substitution mapping (can be randomized)
        mapping = dict(zip(string.ascii_uppercase, string.ascii_uppercase[::-1]))
        reverse_mapping = {v:k for k,v in mapping.items()}
        if operation == "E":
            print("Encrypted:", substitution_encrypt(message, mapping))
        else:
            print("Decrypted:", substitution_decrypt(message, reverse_mapping))

if __name__ == "__main__":
    main()
