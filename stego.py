from PIL import Image as PILImage

END_OF_MESSAGE_MARKER = "1111111111111110"


def text_to_binary(text: str) -> str:
    return "".join(format(ord(ch), "08b") for ch in text)


def binary_to_text(binary_str: str) -> str:
    try:
        return "".join(
            chr(int(binary_str[i : i + 8], 2))
            for i in range(0, len(binary_str) - (len(binary_str) % 8), 8)
        )
    except ValueError:
        return ""


def embed_data_in_image(image_path: str, secret_binary: str, output_path: str) -> None:
    try:
        img = PILImage.open(image_path).convert("RGB")
    except Exception as e:
        raise ValueError(f"Could not open source image: {e}")

    pixels = img.load()
    width, height = img.size
    full_bits = secret_binary + END_OF_MESSAGE_MARKER
    total_bits = len(full_bits)

    if total_bits > width * height * 3:
        raise ValueError("Image is too small to hold this message.")

    bit_idx = 0
    for y in range(height):
        for x in range(width):
            if bit_idx >= total_bits:
                break
            r, g, b = pixels[x, y]

            if bit_idx < total_bits:
                r = (r & 254) | int(full_bits[bit_idx])
                bit_idx += 1
            if bit_idx < total_bits:
                g = (g & 254) | int(full_bits[bit_idx])
                bit_idx += 1
            if bit_idx < total_bits:
                b = (b & 254) | int(full_bits[bit_idx])
                bit_idx += 1

            pixels[x, y] = (r, g, b)
        if bit_idx >= total_bits:
            break

    if not output_path.lower().endswith(".png"):
        output_path += ".png"

    img.save(output_path, "PNG")


def extract_data_from_image(image_path: str) -> str:
    try:
        img = PILImage.open(image_path).convert("RGB")
    except Exception as e:
        raise ValueError(f"Could not read image: {e}")

    pixels = img.load()
    width, height = img.size
    bits = []

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            bits.append(str(r & 1))
            bits.append(str(g & 1))
            bits.append(str(b & 1))

    all_bits = "".join(bits)
    marker_pos = all_bits.find(END_OF_MESSAGE_MARKER)
    if marker_pos == -1:
        raise ValueError("No hidden message marker found in image.")

    return all_bits[:marker_pos]
