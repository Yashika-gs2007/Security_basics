# -*- coding: utf-8 -*-
"""
Created on Tue May 19 15:21:53 2026

@author: yashika
"""

def vigenere_encrypt(plain_text: str, key: str) -> str:
    """
    Encrypts a given plaintext string using the Vigenère Cipher algorithm.
    
    Parameters:
    plain_text (str): The raw message entered by the user.
    key (str): The secret keyword used to determine alphabet shifts.
    
    Returns:
    str: The resulting encrypted ciphertext string.
    """
    cipher_text = []
    
    # Convert the key to uppercase to ensure uniform shift calculations
    key = key.upper()
    key_length = len(key)
    key_index = 0

    # Loop through each individual character in the user's message
    for char in plain_text:
        # Check if the character is an alphabetic letter (ignore spaces/punctuation)
        if char.isalpha():
            # Determine the ASCII base shift depending on character casing (A=65, a=97)
            ascii_offset = 65 if char.isupper() else 97
            
            # Map the message character and key character to a 0-25 scale
            p_val = ord(char) - ascii_offset
            k_val = ord(key[key_index % key_length]) - 65
            
            # Apply standard Vigenère formula: C = (P + K) mod 26
            c_val = (p_val + k_val) % 26
            
            # Convert the new numeric value back to its ASCII character and append
            cipher_text.append(chr(c_val + ascii_offset))
            
            # Move to the next character in the secret keyword sequence
            key_index += 1
        else:
            # Non-alphabetic characters (spaces, symbols) are preserved without shifting
            cipher_text.append(char)
            
    return "".join(cipher_text)


# ==========================================
# MAIN EXECUTION FLOW (User Interaction)
# ==========================================
if __name__ == "__main__":
    print("--- Cryptography Toolkit: Vigenère Cipher Engine ---\n")
    
    # Take real-time inputs from the user
    user_message = input("Enter the secret message to encrypt: ")
    secret_key = input("Enter your secret keyword (Letters only): ")
    
    # Validate that the key contains letters to prevent mathematical errors
    while not secret_key.isalpha():
        print("[Error] The keyword must only contain alphabetic letters.")
        secret_key = input("Please enter a valid keyword: ")
    
    # Execute the encryption function
    encrypted_message = vigenere_encrypt(user_message, secret_key)
    
    # Display the final results to the user
    print("\n" + "="*40)
    print(f"Original Message:  {user_message}")
    print(f"Encrypted Code:    {encrypted_message}")
    print("="*40)