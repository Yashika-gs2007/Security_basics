# StegaCrypt

StegaCrypt is a Python app that hides secret text inside images in two steps: first scrambling the text with a **Vigenère cipher**, then storing the binary bits in the **Least Significant Bit (LSB)** of image pixels.

## How It Works

1. **Encrypt:** Your message is scrambled using a letter key in `VigenereCipher` (`cipher.py`).
2. **Convert to Binary:** The scrambled text becomes 8-bit binary with a 16-bit stop marker at the end (`stego.py`).
3. **Hide in Image:** Bits are placed into the last bit of Red, Green, and Blue pixel values and saved as a `.png` file so compression does not ruin the data.
4. **Extract & Decrypt:** Reading the bits back until the stop marker and decrypting with the same key restores your message.


## Project Files

- `cipher.py` — `VigenereCipher` class with `encrypt()` and `decrypt()` methods.
- `stego.py` — Binary conversion and LSB image hide/extract functions.
- `ui.py` — Desktop GUI for both hiding and extracting messages.


## Flow of Control


<img width="1344" height="756" alt="image" src="https://github.com/user-attachments/assets/0730e4e1-5728-48e5-bf60-24e97e180937" />




