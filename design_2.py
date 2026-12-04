# -*- coding: utf-8 -*-
"""
Created on Fri Jun 19 11:06:05 2026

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
# 2. THE STEGANOGRAPHY ENGINE
# ==========================================
END_OF_MESSAGE_MARKER = "1111111111111110"

def embed_data_in_image(image_path: str, secret_binary: str, output_path: str):
    try:
        img = PILImage.open(image_path)
        img = img.convert("RGB")
    except Exception as e:
        raise ValueError(f"Could not open source image file: {str(e)}")

    pixels = img.load()
    width, height = img.size
    
    full_bitstream = secret_binary + END_OF_MESSAGE_MARKER
    bit_index = 0
    total_bits = len(full_bitstream)

    if total_bits > width * height * 3:
        raise ValueError("Image space insufficient for payload allocation.")

    for y in range(height):
        for x in range(width):
            if bit_index >= total_bits:
                break
                
            r, g, b = pixels[x, y]

            if bit_index < total_bits:
                r = (r & 254) | int(full_bitstream[bit_index])
                bit_index += 1
            if bit_index < total_bits:
                g = (g & 254) | int(full_bitstream[bit_index])
                bit_index += 1
            if bit_index < total_bits:
                b = (b & 254) | int(full_bitstream[bit_index])
                bit_index += 1

            pixels[x, y] = (r, g, b)
            
        if bit_index >= total_bits:
            break

    img.save(output_path, "PNG")

def extract_data_from_image(image_path: str) -> str:
    try:
        img = PILImage.open(image_path)
        img = img.convert("RGB")
    except Exception as e:
        raise ValueError(f"Container read fault: {str(e)}")

    pixels = img.load()
    width, height = img.size
    extracted_bits = []

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            extracted_bits.append(str(r & 1))
            extracted_bits.append(str(g & 1))
            extracted_bits.append(str(b & 1))

    all_bits = "".join(extracted_bits)
    marker_pos = all_bits.find(END_OF_MESSAGE_MARKER)
    if marker_pos == -1:
        raise ValueError("No hidden data signature found.")
        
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
        messagebox.showwarning("Input Error", "All fields are mandatory for encoding.")
        return
    if not key.isalpha():
        messagebox.showwarning("Key Error", "The secret key must contain alphabetic characters only.")
        return

    try:
        cipher_text = vigenere_encrypt(message, key)
        binary_stream = text_to_binary(cipher_text)
        
        embed_data_in_image(src_img, binary_stream, out_img)
        
        output_textbox.delete("1.0", tk.END)
        output_textbox.insert("1.0", cipher_text)
        
        binary_textbox.delete("1.0", tk.END)
        chunked_display = " ".join(binary_stream[i:i+8] for i in range(0, len(binary_stream), 8))
        binary_textbox.insert("1.0", chunked_display)
        
        messagebox.showinfo("Success", "Secret text woven into image canvas successfully.")
    except Exception as e:
        messagebox.showerror("Execution Fault", str(e))

def process_decryption():
    key = key_entry.get().strip()
    src_img = src_img_entry.get().strip()
    
    if not key or not src_img:
        messagebox.showwarning("Input Error", "Secret Key and Source Image fields are mandatory.")
        return

    try:
        extracted_binary = extract_data_from_image(src_img)
        scrambled_ciphertext = binary_to_text(extracted_binary)
        clear_plaintext = vigenere_decrypt(scrambled_ciphertext, key)
        
        output_textbox.delete("1.0", tk.END)
        output_textbox.insert("1.0", clear_plaintext)
        
        binary_textbox.delete("1.0", tk.END)
        binary_textbox.insert("1.0", "[PAYLOAD SUCCESSFULLY EXTRACTED & UNRAVELED]")
        
        messagebox.showinfo("Success", "Hidden lines retrieved successfully.")
    except Exception as e:
        messagebox.showerror("Extraction Fault", str(e))

# ==========================================
# 4. THE VISUAL INTERFACE (Dark Academia)
# ==========================================
root = tk.Tk()
root.title("StegaCrypt")
root.geometry("1150x660")
root.config(bg="#1c1a17")  # Deep charcoal/ink black vintage background

# Unified Aesthetic Styles
bg_dark = "#1c1a17"
parchment_tint = "#f5f2eb"
antique_gold = "#c49a62"
muted_text = "#8a817c"

lbl_config = {
    "font": ("Georgia", 10, "italic"), 
    "fg": muted_text, 
    "bg": bg_dark
}

input_textbox_config = {
    "font": ("Georgia", 11),
    "bg": "#26231f",        # Dark velvet brown slate
    "fg": parchment_tint,
    "insertbackground": parchment_tint,  # High-visibility cream color typing cursor
    "relief": "solid",
    "bd": 1,
    "highlightbackground": "#3d3730",
    "highlightcolor": antique_gold
}

input_entry_config = {
    "font": ("Georgia", 11),
    "bg": "#26231f",
    "fg": parchment_tint,
    "insertbackground": parchment_tint,
    "relief": "solid",
    "bd": 1,
    "highlightbackground": "#3d3730",
    "highlightcolor": antique_gold
}

console_config = {
    "font": ("Courier", 10),
    "bg": "#151412",        # Extra deep inkwell well
    "fg": antique_gold,     # Elegant vintage brass output text
    "insertbackground": antique_gold,
    "relief": "solid",
    "bd": 1,
    "highlightbackground": "#2a2622"
}

# Elegant Main Header Title Banner
title_label = tk.Label(root, text="StegaCrypt", font=("Georgia", 30, "bold"), fg=antique_gold, bg=bg_dark)
title_label.pack(pady=(25, 25))

# SPLIT SIDE-BY-SIDE CONTAINER WORKSPACE
workspace_container = tk.Frame(root, bg=bg_dark)
workspace_container.pack(fill="both", expand=True, padx=45, pady=(0, 20))

# --- LEFT COLUMN: SECRETS WORKSPACE PANEL ---
left_panel = tk.Frame(workspace_container, bg=bg_dark)
left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 35))

# Message Input Entry
tk.Label(left_panel, text="✦ Original Manuscript / Plaintext Text", **lbl_config).pack(anchor="w", pady=(0, 4))
message_textbox = tk.Text(left_panel, height=5, width=50, **input_textbox_config)
message_textbox.pack(pady=(0, 15))

# Secret Cipher Key Entry
tk.Label(left_panel, text="✦ Secret Cryptographic Key (Letters Only)", **lbl_config).pack(anchor="w", pady=(0, 4))
key_entry = tk.Entry(left_panel, width=50, **input_entry_config)
key_entry.pack(pady=(0, 15), ipady=5)

# Source Cover Image Input File Path
tk.Label(left_panel, text="✦ Cover Image Source Path (input.png / input.jpg)", **lbl_config).pack(anchor="w", pady=(0, 4))
src_img_entry = tk.Entry(left_panel, width=50, **input_entry_config)
src_img_entry.pack(pady=(0, 15), ipady=5)

# Output Save Target Image File Path
tk.Label(left_panel, text="✦ Saved Codex Export Destination Path (.png)", **lbl_config).pack(anchor="w", pady=(0, 4))
out_img_entry = tk.Entry(left_panel, width=50, **input_entry_config)
out_img_entry.pack(pady=(0, 22), ipady=5)

# Actions Row Buttons Box Container Frame
action_box = tk.Frame(left_panel, bg=bg_dark)
action_box.pack(anchor="w")

encrypt_btn = tk.Button(
    action_box, 
    text="Conceal Message", 
    font=("Georgia", 10, "bold"), 
    bg="#334237",              # Dark Ivy Green
    fg=parchment_tint, 
    width=21, 
    height=2,
    relief="flat",
    activebackground="#243027",
    activeforeground=parchment_tint
)
encrypt_btn.config(command=process_encryption)
encrypt_btn.grid(row=0, column=0, padx=(0, 15))

decrypt_btn = tk.Button(
    action_box, 
    text="Unveil Message", 
    font=("Georgia", 10, "bold"), 
    bg="#5c2528",              # Vintage Crimson / Burgundy 
    fg=parchment_tint, 
    width=21, 
    height=2,
    relief="flat",
    activebackground="#421a1c",
    activeforeground=parchment_tint
)
decrypt_btn.config(command=process_decryption)
decrypt_btn.grid(row=0, column=1)

# --- RIGHT COLUMN: CHRONICLE READING GLASS CONSOLE PANEL ---
right_panel = tk.Frame(workspace_container, bg=bg_dark)
right_panel.grid(row=0, column=1, sticky="nsew")

# Translated Code Readout Textbox Field Block Area
tk.Label(right_panel, text="✦ Translated Letterform Output Ciphertext", **lbl_config).pack(anchor="w", pady=(0, 4))
output_textbox = tk.Text(right_panel, height=8, width=55, **console_config)
output_textbox.pack(pady=(0, 20))

# Live System Stream Raw Binary Tracking Bitstream Panel Block
tk.Label(right_panel, text="✦ Serialized Binary Fragment Overlay Signature Map", **lbl_config).pack(anchor="w", pady=(0, 4))
binary_textbox = tk.Text(right_panel, height=8, width=55, **console_config)
binary_textbox.pack(pady=(0, 10))

# Balance column weights symmetrically
workspace_container.columnconfigure(0, weight=1)
workspace_container.columnconfigure(1, weight=1)

root.mainloop()