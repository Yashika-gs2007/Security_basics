import tkinter as tk
from tkinter import messagebox

from cipher import VigenereCipher
from stego import (
    binary_to_text,
    embed_data_in_image,
    extract_data_from_image,
    text_to_binary,
)


def process_encryption():
    message = message_textbox.get("1.0", tk.END).strip()
    key = key_entry.get().strip()
    src_img = src_img_entry.get().strip()
    out_img = out_img_entry.get().strip()

    if not all([message, key, src_img, out_img]):
        messagebox.showwarning("Input Error", "All fields are mandatory for encoding.")
        return

    try:
        cipher = VigenereCipher(key)
        cipher_text = cipher.encrypt(message)
        binary_stream = text_to_binary(cipher_text)

        embed_data_in_image(src_img, binary_stream, out_img)

        output_textbox.delete("1.0", tk.END)
        output_textbox.insert("1.0", cipher_text)

        binary_textbox.delete("1.0", tk.END)
        chunked_display = " ".join(
            binary_stream[i : i + 8] for i in range(0, len(binary_stream), 8)
        )
        binary_textbox.insert("1.0", chunked_display)

        messagebox.showinfo("Success", "Secret text woven into image canvas successfully.")
    except Exception as e:
        messagebox.showerror("Execution Fault", str(e))


def process_decryption():
    key = key_entry.get().strip()
    src_img = src_img_entry.get().strip()

    if not key or not src_img:
        messagebox.showwarning(
            "Input Error", "Secret Key and Cover Image Source Path are mandatory."
        )
        return

    try:
        cipher = VigenereCipher(key)
        extracted_binary = extract_data_from_image(src_img)
        scrambled_ciphertext = binary_to_text(extracted_binary)
        clear_plaintext = cipher.decrypt(scrambled_ciphertext)

        output_textbox.delete("1.0", tk.END)
        output_textbox.insert("1.0", clear_plaintext)

        binary_textbox.delete("1.0", tk.END)
        binary_textbox.insert("1.0", "[PAYLOAD SUCCESSFULLY EXTRACTED & UNRAVELED]")

        messagebox.showinfo("Success", "Hidden lines retrieved successfully.")
    except Exception as e:
        messagebox.showerror("Extraction Fault", str(e))


# ==========================================
# THE VISUAL INTERFACE (Dark Academia)
# ==========================================
root = tk.Tk()
root.title("StegaCrypt")
root.geometry("1150x660")
root.config(bg="#1c1a17")

bg_dark = "#1c1a17"
parchment_tint = "#f5f2eb"
antique_gold = "#c49a62"
muted_text = "#8a817c"

lbl_config = {
    "font": ("Georgia", 10, "italic"),
    "fg": muted_text,
    "bg": bg_dark,
}

input_textbox_config = {
    "font": ("Georgia", 11),
    "bg": "#26231f",
    "fg": parchment_tint,
    "insertbackground": parchment_tint,
    "relief": "solid",
    "bd": 1,
    "highlightbackground": "#3d3730",
    "highlightcolor": antique_gold,
}

input_entry_config = {
    "font": ("Georgia", 11),
    "bg": "#26231f",
    "fg": parchment_tint,
    "insertbackground": parchment_tint,
    "relief": "solid",
    "bd": 1,
    "highlightbackground": "#3d3730",
    "highlightcolor": antique_gold,
}

console_config = {
    "font": ("Courier", 10),
    "bg": "#151412",
    "fg": antique_gold,
    "insertbackground": antique_gold,
    "relief": "solid",
    "bd": 1,
    "highlightbackground": "#2a2622",
}

title_label = tk.Label(
    root, text="StegaCrypt", font=("Georgia", 30, "bold"), fg=antique_gold, bg=bg_dark
)
title_label.pack(pady=(25, 25))

workspace_container = tk.Frame(root, bg=bg_dark)
workspace_container.pack(fill="both", expand=True, padx=45, pady=(0, 20))

# --- LEFT COLUMN: SECRETS WORKSPACE PANEL ---
left_panel = tk.Frame(workspace_container, bg=bg_dark)
left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 35))

tk.Label(
    left_panel, text="✦ Original Manuscript / Plaintext Text", **lbl_config
).pack(anchor="w", pady=(0, 4))
message_textbox = tk.Text(left_panel, height=5, width=50, **input_textbox_config)
message_textbox.pack(pady=(0, 15))

tk.Label(
    left_panel, text="✦ Secret Cryptographic Key (Letters Only)", **lbl_config
).pack(anchor="w", pady=(0, 4))
key_entry = tk.Entry(left_panel, width=50, **input_entry_config)
key_entry.pack(pady=(0, 15), ipady=5)

tk.Label(
    left_panel, text="✦ Cover Image Source Path (input.png / input.jpg)", **lbl_config
).pack(anchor="w", pady=(0, 4))
src_img_entry = tk.Entry(left_panel, width=50, **input_entry_config)
src_img_entry.pack(pady=(0, 15), ipady=5)

tk.Label(
    left_panel, text="✦ Saved Codex Export Destination Path (.png)", **lbl_config
).pack(anchor="w", pady=(0, 4))
out_img_entry = tk.Entry(left_panel, width=50, **input_entry_config)
out_img_entry.pack(pady=(0, 22), ipady=5)

action_box = tk.Frame(left_panel, bg=bg_dark)
action_box.pack(anchor="w")

encrypt_btn = tk.Button(
    action_box,
    text="Conceal Message",
    font=("Georgia", 10, "bold"),
    bg="#334237",
    fg=parchment_tint,
    width=21,
    height=2,
    relief="flat",
    activebackground="#243027",
    activeforeground=parchment_tint,
    command=process_encryption,
)
encrypt_btn.grid(row=0, column=0, padx=(0, 15))

decrypt_btn = tk.Button(
    action_box,
    text="Unveil Message",
    font=("Georgia", 10, "bold"),
    bg="#5c2528",
    fg=parchment_tint,
    width=21,
    height=2,
    relief="flat",
    activebackground="#421a1c",
    activeforeground=parchment_tint,
    command=process_decryption,
)
decrypt_btn.grid(row=0, column=1)

# --- RIGHT COLUMN: CHRONICLE READING GLASS CONSOLE PANEL ---
right_panel = tk.Frame(workspace_container, bg=bg_dark)
right_panel.grid(row=0, column=1, sticky="nsew")

tk.Label(
    right_panel, text="✦ Translated Letterform Output Ciphertext", **lbl_config
).pack(anchor="w", pady=(0, 4))
output_textbox = tk.Text(right_panel, height=8, width=55, **console_config)
output_textbox.pack(pady=(0, 20))

tk.Label(
    right_panel, text="✦ Serialized Binary Fragment Overlay Signature Map", **lbl_config
).pack(anchor="w", pady=(0, 4))
binary_textbox = tk.Text(right_panel, height=8, width=55, **console_config)
binary_textbox.pack(pady=(0, 10))

workspace_container.columnconfigure(0, weight=1)
workspace_container.columnconfigure(1, weight=1)

if __name__ == "__main__":
    root.mainloop()
