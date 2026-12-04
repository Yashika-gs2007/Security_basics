# Steganography

# StegaCrypt

StegaCrypt is a Python project that hides secret messages inside images in two steps: first scrambling the text with a **Vigenère cipher**, and then tucking that scrambled text inside an image using **LSB (Least Significant Bit) steganography** so the picture still looks normal.

---

## How It Works

1. **Scrambles your message (Encryption):** Uses a Vigenère cipher with your secret word key to turn readable text into scrambled letters, while keeping spaces and punctuation as they are.
2. **Turns it into binary:** Converts each scrambled character into an 8-bit binary code and adds a 16-bit stop mark (`1111111111111110`) at the end so the program knows where the message stops.
3. **Hides it in the image (Steganography):** Changes the very last bit of the Red, Green, and Blue values in the image's pixels to store the binary bits. Because the change is tiny, you cannot see any difference in the picture.
4. **Saves as PNG:** Saves the output as a `.png` file so image compression does not mess up the hidden bits.

---

## Files in This Project

* `cipher.py` — A simple command-line script to test Vigenère encryption.
* `complete.py` — A desktop app (light theme) to hide and unhide messages in images.
* `design_2.py` — A desktop app (dark theme) with two side-by-side panels showing the output text and binary bits.
* `sample_1.jpg` — A sample picture to test with.
* `sample_1_output.jpg` — An example result showing the image looks the same after hiding data.
