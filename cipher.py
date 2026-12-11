class VigenereCipher:
    def __init__(self, key: str):
        if not key or not key.isalpha():
            raise ValueError("Key must contain alphabetic letters only.")
        self.key = key.upper()

    def encrypt(self, plain_text: str) -> str:
        result = []
        key_len = len(self.key)
        key_idx = 0

        for ch in plain_text:
            if ch.isalpha():
                offset = 65 if ch.isupper() else 97
                p = ord(ch) - offset
                k = ord(self.key[key_idx % key_len]) - 65
                c = (p + k) % 26
                result.append(chr(c + offset))
                key_idx += 1
            else:
                result.append(ch)

        return "".join(result)

    def decrypt(self, cipher_text: str) -> str:
        result = []
        key_len = len(self.key)
        key_idx = 0

        for ch in cipher_text:
            if ch.isalpha():
                offset = 65 if ch.isupper() else 97
                c = ord(ch) - offset
                k = ord(self.key[key_idx % key_len]) - 65
                p = (c - k + 26) % 26
                result.append(chr(p + offset))
                key_idx += 1
            else:
                result.append(ch)

        return "".join(result)
