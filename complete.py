# -*- coding: utf-8 -*-
"""
Created on Sun May 24 10:13:26 2026

@author: yashika
"""

import tkinter as tk
from tkinter import messagebox
from PIL import Image as PILImage

# ==========================================
# 1. THE CRYPTOGRAPHY LOGIC (Vigenère Module)
# ==========================================
def vigenere_encrypt(plain_text: str, key: str) -> str:
    cipher_text = []
    key = key.upper()
    key_length = len(key)
    key_index = 0

    for char in plain_text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            p_val = ord(char) - ascii_offset
            k_val = ord(key[key_index % key_length]) - 65
            c_val = (p_val + k_val) % 26
            cipher_text.append(chr(c_val + ascii_offset))
            key_index += 1
        else:
            cipher_text.append(char)
    return "".join(cipher_text)

def vigenere_decrypt(cipher_text: str, key: str) -> str:
    plain_text = []
    key = key.upper()
    key_length = len(key)
    key_index = 0

    for char in cipher_text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            c_val = ord(char) - ascii_offset
            k_val = ord(key[key_index % key_length]) - 65
            p_val = (c_val - k_val + 26) % 26
            plain_text.append(chr(p_val + ascii_offset))
            key_index += 1
        else:
            plain_text.append(char)
    return "".join(plain_text)

def text_to_binary(text: str) -> str:
    return "".join(format(ord(char), '08b') for char in text)

def binary_to_text(binary_str: str) -> str:
    try:
        return "".join(chr(int(binary_str[i:i+8], 2)) for i in range(0, len(binary_str), 8))
    except ValueError:
        return ""

# ==========================================
# 2. THE STEGANOGRAPHY ENGINE (LSB Image Hiding)
# ==========================================
# 16-bit rare binary marker acting as a 'stop sign' for our pixel decoding loop
END_OF_MESSAGE_MARKER = "1111111111111110"

def embed_data_in_image(image_path: str, secret_binary: str, output_path: str):
    """Injects a binary bitstream into the LSB slots of an image's pixel channels."""
    try:
        img = PILImage.open(image_path)
        # Force conversion to standard RGB format to drop unpredictable Alpha transparency structures
        img = img.convert("RGB")
    except Exception as e:
        raise ValueError(f"Could not open source image file: {str(e)}")

    pixels = img.load()
    width, height = img.size
    
    # Append the stop-marker to the binary stream so the extraction engine knows when to stop reading
    full_bitstream = secret_binary + END_OF_MESSAGE_MARKER
    bit_index = 0
    total_bits = len(full_bitstream)

    # Check if the image size is large enough to hold our secret bitstream string
    if total_bits > width * height * 3:
        raise ValueError("The selected image is too small to store this amount of text data safely.")

    # Sweep through the coordinates of the image row by row, pixel by pixel
    for y in range(height):
        for x in range(width):
            if bit_index >= total_bits:
                break
                
            r, g, b = pixels[x, y]

            # Modify Red channel LSB slot if bits are left in queue
            if bit_index < total_bits:
                r = (r & 254) | int(full_bitstream[bit_index])
                bit_index += 1
            # Modify Green channel LSB slot
            if bit_index < total_bits:
                g = (g & 254) | int(full_bitstream[bit_index])
                bit_index += 1
            # Modify Blue channel LSB slot
            if bit_index < total_bits:
                b = (b & 254) | int(full_bitstream[bit_index])
                bit_index += 1

            # Commit the newly altered color data structure back onto the pixel coordinate canvas
            pixels[x, y] = (r, g, b)
            
        if bit_index >= total_bits:
            break

    # Save out as an uncompressed, lossless PNG structure to protect the trailing bits from compression damage
    img.save(output_path, "PNG")

def extract_data_from_image(image_path: str) -> str:
    """Reads LSB positions across an image until encountering our custom end marker sequence."""
    try:
        img = PILImage.open(image_path)
        img = img.convert("RGB")
    except Exception as e:
        raise ValueError(f"Could not read target data image container: {str(e)}")

    pixels = img.load()
    width, height = img.size
    extracted_bits = []

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            
            # Pull out the last bit using a bitwise AND operator (odd number = 1, even number = 0)
            extracted_bits.append(str(r & 1))
            extracted_bits.append(str(g & 1))
            extracted_bits.append(str(b & 1))

    # Join our array into a single massive string sequence
    all_bits = "".join(extracted_bits)
    
    # Locate the stop sign index marker positions inside the data stream string
    marker_pos = all_bits.find(END_OF_MESSAGE_MARKER)
    if marker_pos == -1:
        raise ValueError("No hidden binary data signature detected inside this image container.")
        
    return all_bits[:marker_pos]

# ==========================================
# 3. INTERFACE PROCESS LOGIC 
# ==========================================
def process_encryption():
    message = message_textbox.get("1.0", tk.END).strip()
    key = key_entry.get().strip()
    src_img = src_img_entry.get().strip()
    out_img = out_img_entry.get().strip()
    
    if not all([message, key, src_img, out_img]):
        messagebox.showwarning("Input Error", "All fields are mandatory for text-to-image encoding tracks.")
        return
    if not key.isalpha():
        messagebox.showwarning("Key Error", "The secret key must contain alphabetic characters only.")
        return

    try:
        # Run standard Vigenère text obfuscation tracking
        cipher_text = vigenere_encrypt(message, key)
        # Convert scrambled characters into a tight binary string sequence
        binary_stream = text_to_binary(cipher_text)
        
        # Embed the payload deep into pixels
        embed_data_in_image(src_img, binary_stream, out_img)
        
        output_textbox.delete("1.0", tk.END)
        output_textbox.insert("1.0", cipher_text)
        
        binary_textbox.delete("1.0", tk.END)
        # Chunk output visuals inside the window tracking block for readability
        chunked_display = " ".join(binary_stream[i:i+8] for i in range(0, len(binary_stream), 8))
        binary_textbox.insert("1.0", chunked_display)
        
        messagebox.showinfo("Success", "Message encrypted and hidden inside image successfully!")
    except Exception as e:
        messagebox.showerror("Execution Fault", str(e))

def process_decryption():
    key = key_entry.get().strip()
    src_img = src_img_entry.get().strip()
    
    if not key or not src_img:
        messagebox.showwarning("Input Error", "Secret Key and Source Image fields are mandatory to decode data.")
        return

    try:
        # Pull raw data directly out of picture pixel channels
        extracted_binary = extract_data_from_image(src_img)
        
        # Translate bit groupings back to scrambled strings
        scrambled_ciphertext = binary_to_text(extracted_binary)
        
        # Decrypt Vigenère layer
        clear_plaintext = vigenere_decrypt(scrambled_ciphertext, key)
        
        # Render standard output blocks
        output_textbox.delete("1.0", tk.END)
        output_textbox.insert("1.0", clear_plaintext)
        
        binary_textbox.delete("1.0", tk.END)
        binary_textbox.insert("1.0", "[Data Decoded and Extracted Successfully]")
        
        messagebox.showinfo("Success", "Hidden message extracted and decoded successfully!")
    except Exception as e:
        messagebox.showerror("Extraction Fault", str(e))

# ==========================================
# 4. WINDOW LAYOUT DEFINITION
# ==========================================
root = tk.Tk()
root.title("Steganography & Cryptography Toolkit")
root.geometry("1200x705")
root.config(bg="#ffe4c4")

# Title Header
title_label = tk.Label(root, text="StegaCrypt", font=("Monotype Corsiva", 50, "bold" ), fg="#001f3f", bg="#ffe4c4")
title_label.pack(pady=20)

# Message Panel Field
lbl_msg = tk.Label(root, text="Message Input Panel (Plain text for Encrypt / Leave blank for Decrypt):", font=("Georgia", 12, "bold"), fg="#001f3f", bg="#ffe4c4")
lbl_msg.pack(anchor="w", padx=40)
message_textbox = tk.Text(root, height=4, width=40, font=("Georgia", 12), bg="#fff8e7", fg="#001f3f", )
message_textbox.pack(pady=4,padx=30)

# Key Input Panel Field
lbl_key = tk.Label(root, text="Secret Key (Letters Only):", font=("Georgia", 12, "bold"), fg="#001f3f", bg="#ffe4c4")
lbl_key.pack(anchor="w", padx=40, pady=(5, 0))
key_entry = tk.Entry(root, width=50, font=("Georgia", 10, "bold"),bg="#fff8e7", fg="#001f3f", insertbackground="white")
key_entry.pack(anchor="w", padx=40, pady=4)

# Image Paths Panel Fields
lbl_src_img = tk.Label(root, text="Source Cover Image Path (e.g., input.png / input.jpg):", font=("Georgia", 12, "bold"), fg="#001f3f", bg="#ffe4c4")
lbl_src_img.pack(anchor="w", padx=40, pady=(5, 0))
src_img_entry = tk.Entry(root, width=50, font=("Georgia", 12), bg="#fff8e7", fg="#001f3f", insertbackground="white")
src_img_entry.pack(anchor="w", padx=40, pady=4)

lbl_out_img = tk.Label(root, text="Output Image Save Path (Must end in .png for Encrypt track):", font=("Georgia", 12, "bold"), fg="#001f3f", bg="#ffe4c4")
lbl_out_img.pack(anchor="w", padx=40, pady=(5, 0))
out_img_entry = tk.Entry(root, width=50, font=("Georgia", 12), bg="#fff8e7", fg="#001f3f", insertbackground="white")
out_img_entry.pack(anchor="w", padx=40, pady=4)

# Core Interactive Triggers Frame
button_frame = tk.Frame(root, bg="#ffe4c4")
button_frame.pack(pady=12)

encrypt_btn = tk.Button(button_frame, text="Hide inside Image", font=("Georgia", 10, "bold"), bg="#0066cc", fg="#ffffff", width=20, command=process_encryption)
encrypt_btn.grid(row=0, column=0, padx=10)

decrypt_btn = tk.Button(button_frame, text=" Extract from Image", font=("Georgia", 10, "bold"), bg="#cc3333", fg="#ffffff", width=20, command=process_decryption)
decrypt_btn.grid(row=0, column=1, padx=10)

# Output Displays
lbl_out = tk.Label(root, text="Resulting Plaintext/Ciphertext Output:", font=("Georgia", 12, "bold"), fg="#001f3f", bg="#ffe4c4")
lbl_out.pack(anchor="w", padx=40, pady=(5, 0))
output_textbox = tk.Text(root, height=4, width=40, font=("Georgia", 12), bg="#fff8e7", fg="#001f3f")
output_textbox.pack(pady=4)

lbl_bin = tk.Label(root, text="Extracted Binary Stream Signature Map:", font=("Georgia", 12, "bold"), fg="#001f3f", bg="#ffe4c4")
lbl_bin.pack(anchor="w", padx=40, pady=(5, 0))
binary_textbox = tk.Text(root, height=4, width=60, font=("Georgia", 12), bg="#fff8e7", fg="#001f3f")
binary_textbox.pack(pady=4)

root.mainloop()