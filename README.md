# Multi-Algorithm Encryption/Decryption in Python

An interactive Python program that allows you to **encrypt** and **decrypt messages** using multiple classic and modern cipher algorithms.  

---

## Table of Contents

- [Overview](#overview)  
- [Features](#features)  
- [Algorithms Included](#algorithms-included)  
- [How to Use](#how-to-use)  
- [Installation](#installation)  
- [Example](#example)   

---

## Overview

This program is designed for anyone who wants to experiment with different encryption techniques. It is **interactive**, user-friendly, and handles both uppercase and lowercase letters, as well as numbers and special characters.

---

## Features

- Encrypt and decrypt text with multiple algorithms  
- Supports both **simple and key-based ciphers**  
- Handles text with spaces, numbers, and special characters  
- Easy-to-use interactive menu  

---

## Algorithms Included

1. **Caesar Cipher** – Shifts letters by a specified number  
2. **Reverse Cipher** – Reverses the text  
3. **Atbash Cipher** – Maps letters to their opposite (A↔Z, B↔Y)  
4. **XOR Cipher** – Uses a numeric key for character-based encryption  
5. **ROT13 Cipher** – Rotates letters by 13 positions  
6. **Vigenère Cipher** – Key-based alphabetic substitution  
7. **Simple Substitution Cipher** – Shuffles the alphabet (default: reversed alphabet)  

---

## How to Use

1. Run the Python script:

```bash
python multi_cipher.py
```
2. Choose the algorithm (1-7) from the menu

3. Choose Encrypt (E) or Decrypt (D)

4. Enter your message

5. If required, enter a shift value or key

6. Receive the encrypted or decrypted message instantly

---

## Installation

1. Make sure Python 3.x is installed

2. Clone the repository:
```
git clone https://github.com/DH4N453K4R4N/multi-algorithm-cipher.git
```
3. Navigate to the project directory:
```
cd multi-algorithm-cipher
```
4. Run the script:
```
python multi_cipher.py
```

---

## Example
```
=== Multi-Algorithm Encryption/Decryption ===
Choose an algorithm:
1. Caesar Cipher
2. Reverse Cipher
3. Atbash Cipher
4. XOR Cipher
5. ROT13 Cipher
6. Vigenère Cipher
7. Simple Substitution Cipher
Enter choice (1-7): 1
Do you want to Encrypt (E) or Decrypt (D)? E
Enter your message: Hello World
Enter the shift (number of letters): 3
Encrypted: Khoor Zruog
```
