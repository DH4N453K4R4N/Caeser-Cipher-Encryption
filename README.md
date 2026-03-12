# Caesar Cipher in Python

A simple interactive Python program to **encrypt** and **decrypt** messages using the classic **Caesar Cipher** technique.

## Table of Contents

- [Overview](#overview)  
- [Features](#features)  
- [How to Use](#how-to-use)  
- [Installation](#installation)  
- [Example](#example)  
- [License](#license)  

## Overview

The Caesar Cipher is one of the oldest known encryption techniques. It works by **shifting each letter in a message by a fixed number of positions** down the alphabet. This program allows users to **encrypt** or **decrypt** messages interactively.

## Features

- Encrypt a message with a given shift.  
- Decrypt a message with a given shift.  
- Handles both uppercase and lowercase letters.  
- Ignores numbers, spaces, and special characters.  
- Simple and interactive command-line interface.  

## How to Use

1. Run the Python script:  

```bash
python caesar_cipher.py
```
2. Choose whether to Encrypt (E) or Decrypt (D).

3. Enter your message.

4. Enter the shift value (number of letters to shift).

5. Get the encrypted or decrypted message instantly.

## Installation

1. Make sure you have Python 3.x installed.

2. Clone the repository:
```
git clone https://github.com/your-username/caesar-cipher.git
```
3. Navigate to the project directory:
```
cd caesar-cipher
```
4. Run the script:
```
python caesar_cipher.py
```
## Example
```
=== Caesar Cipher ===
Do you want to Encrypt (E) or Decrypt (D)? E
Enter your message: Hello World!
Enter the shift (number of letters to shift): 3
Encrypted message: Khoor Zruog!
```
```
=== Caesar Cipher ===
Do you want to Encrypt (E) or Decrypt (D)? D
Enter your message: Khoor Zruog!
Enter the shift (number of letters to shift): 3
Decrypted message: Hello World!
```
